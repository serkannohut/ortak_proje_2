
import requests


class ApiServiceError(Exception):
    """API veya veri çekme sırasında oluşan hatalar."""


def get_weather(city: str):
    city_clean = city.strip()
    if not city_clean:
        raise ApiServiceError("Lütfen bir şehir adı girin (boş bırakılamaz).")

    try:
        geo_url = (
            f"https://geocoding-api.open-meteo.com/v1/search"
            f"?name={city_clean}&count=1&language=tr"
        )
        geo_response = requests.get(geo_url, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        results = geo_data.get("results") or []
        if not results:
            raise ApiServiceError(
                f"'{city_clean}' için konum bulunamadı. Lütfen geçerli bir şehir adı girin."
            )

        place = results[0]
        lat = place["latitude"]
        lon = place["longitude"]

        weather_url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current_weather=true&current=relative_humidity_2m"
        )
        weather_response = requests.get(weather_url, timeout=10)
        weather_response.raise_for_status()
        payload = weather_response.json()

        weather_data = payload.get("current_weather")
        if not weather_data:
            raise ApiServiceError(
                "Seçilen konum için güncel hava durumu verisi alınamadı."
            )

        current_extra = payload.get("current") or {}
        if "relative_humidity_2m" in current_extra:
            weather_data["humidity"] = current_extra["relative_humidity_2m"]

        return place, weather_data

    except ApiServiceError:
        raise
    except requests.RequestException as exc:
        raise ApiServiceError(f"Ağ veya API isteği hatası: {exc}") from exc