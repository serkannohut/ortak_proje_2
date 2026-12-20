
import sqlite3
from datetime import datetime
from pathlib import Path

DEFAULT_DB_PATH = Path("data") / "assistant.db"


def _connect(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    """Veritabanı klasörünü oluşturur ve bağlantıyı açar."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: Path = DEFAULT_DB_PATH) -> None:
    """Favorites ve history tablolarını yoksa oluşturur."""
    with _connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                country TEXT,
                temperature REAL,
                windspeed REAL,
                humidity REAL,
                queried_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL UNIQUE COLLATE NOCASE,
                country TEXT,
                latitude REAL,
                longitude REAL,
                last_temperature REAL,
                note TEXT DEFAULT '',
                saved_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def add_history(place: dict, weather: dict, db_path: Path = DEFAULT_DB_PATH) -> dict:
    """Create (Geçmiş): Yapılan sorguyu history tablosuna ekler."""
    init_db(db_path)
    entry = {
        "city": (place.get("name") or "").strip(),
        "country": place.get("country", ""),
        "temperature": weather.get("temperature"),
        "windspeed": weather.get("windspeed"),
        "humidity": weather.get("humidity"),
        "queried_at": datetime.now().isoformat(timespec="seconds"),
    }
    with _connect(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO history (city, country, temperature, windspeed, humidity, queried_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                entry["city"],
                entry["country"],
                entry["temperature"],
                entry["windspeed"],
                entry["humidity"],
                entry["queried_at"],
            ),
        )
        conn.commit()
        entry["id"] = cursor.lastrowid
    return entry


def add_favorite(
    place: dict,
    weather: dict | None = None,
    note: str = "",
    db_path: Path = DEFAULT_DB_PATH,
) -> tuple[bool, str]:
    """Create/Update (Favori): Şehri ekler; zaten varsa not/bilgiyi günceller."""
    init_db(db_path)
    city_name = (place.get("name") or "").strip()
    if not city_name:
        return False, "Şehir adı boş olduğu için favoriye eklenemedi."

    now = datetime.now().isoformat(timespec="seconds")
    temp = weather.get("temperature") if weather else None

    with _connect(db_path) as conn:
        existing = conn.execute(
            "SELECT id, note FROM favorites WHERE city = ? COLLATE NOCASE",
            (city_name,),
        ).fetchone()

        final_note = note.strip() if note.strip() else (existing["note"] if existing else "")

        conn.execute(
            """
            INSERT INTO favorites (city, country, latitude, longitude, last_temperature, note, saved_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(city) DO UPDATE SET
                country = excluded.country,
                latitude = excluded.latitude,
                longitude = excluded.longitude,
                last_temperature = COALESCE(excluded.last_temperature, favorites.last_temperature),
                note = excluded.note,
                saved_at = excluded.saved_at
            """,
            (
                city_name,
                place.get("country", ""),
                place.get("latitude"),
                place.get("longitude"),
                temp,
                final_note,
                now,
            ),
        )
        conn.commit()

    if existing:
        return True, f"'{city_name}' favorilerde güncellendi."
    return True, f"'{city_name}' favorilere eklendi."


def list_favorites(db_path: Path = DEFAULT_DB_PATH) -> list[dict]:
    """Read (Favori): Kayıtlı favorileri liste olarak döner."""
    init_db(db_path)
    with _connect(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM favorites ORDER BY saved_at DESC, id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def list_history(limit: int = 50, db_path: Path = DEFAULT_DB_PATH) -> list[dict]:
    """Read (Geçmiş): Son sorguları liste olarak döner."""
    init_db(db_path)
    with _connect(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM history ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]


def delete_favorite(city_or_index: str | int, db_path: Path = DEFAULT_DB_PATH) -> tuple[bool, str]:
    """Delete (Favori): 1 tabanlı sıra numarası veya şehir adına göre favori siler."""
    init_db(db_path)
    favorites = list_favorites(db_path)

    if isinstance(city_or_index, int):
        idx = city_or_index - 1
        if 0 <= idx < len(favorites):
            target_id = favorites[idx]["id"]
            city_name = favorites[idx]["city"]
            with _connect(db_path) as conn:
                conn.execute("DELETE FROM favorites WHERE id = ?", (target_id,))
                conn.commit()
            return True, f"'{city_name}' favorilerden silindi."
        return False, "Geçersiz favori numarası."

    city_name = str(city_or_index).strip()
    with _connect(db_path) as conn:
        cur = conn.execute(
            "DELETE FROM favorites WHERE city = ? COLLATE NOCASE",
            (city_name,),
        )
        conn.commit()

    if cur.rowcount > 0:
        return True, f"'{city_name}' favorilerden silindi."
    return False, f"'{city_name}' favorilerde bulunamadı."