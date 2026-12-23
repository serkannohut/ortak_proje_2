# edit den Toggle Line Comment secınce hepsı yorum satırı 
# import requests

# def get_weather(city: str):
#     geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=tr"
#     geo_data = requests.get(geo_url, timeout=10).json()
#     place = geo_data["results"][0]

#     weather_url = (
#         f"https://api.open-meteo.com/v1/forecast?"
#         f"latitude={place['latitude']}&longitude={place['longitude']}&current_weather=true"
#     )
#     weather_data = requests.get(weather_url, timeout=10).json()["current_weather"]
#     return place, weather_data

# def print_weather(place: dict, weather: dict):
#     print("\n" + "=" * 40)
#     print(f"  Konum      : {place['name']}, {place.get('country', '')}")
#     print(f"  Sıcaklık   : {weather['temperature']} °C")
#     print(f"  Rüzgâr     : {weather['windspeed']} km/s")
#     print("=" * 40 + "\n")

# if __name__ == "__main__":
#     city_input = input("Hava durumunu öğrenmek istediğiniz şehri girin: ").strip()
#     place_info, current = get_weather(city_input)
#     print_weather(place_info, current)}

from api_service import get_weather, ApiServiceError

from storage import (
    init_db,
    add_history,
    add_favorite,
    list_favorites,
    list_history,
    delete_favorite
)

def show_menu():
    print("\n" + "=" * 40)
    print("          AKILLI ASİSTAN")
    print("=" * 40)
    print("1. Yeni Sorgu Yap")
    print("2. Favorileri / Geçmişi Gör")
    print("3. Favori Sil")
    print("4. Çıkış")
    print("=" * 40)



def print_weather(place: dict, weather: dict):
    print("\n" + "=" * 40)
    print(f"  Konum      : {place['name']}, {place.get('country', '')}")
    print(f"  Sıcaklık   : {weather['temperature']} °C")
    print(f"  Rüzgâr     : {weather['windspeed']} km/s")
    print("=" * 40 + "\n")

def new_query():
    city_input = input("Şehir adı girin: ").strip()

    if not city_input:
        print("Şehir adı boş bırakılamaz!")
        return

    try:
        place_info, current = get_weather(city_input)

        print_weather(place_info, current)

        add_history(place_info, current)
        print("Sorgu geçmişe kaydedildi.")

        answer = input("Favorilere eklemek ister misiniz? (e/h): ")

        if answer.lower() == "e":
            note = input("Not eklemek ister misiniz?: ")

            success, message = add_favorite(
                place_info,
                current,
                note
            )

            print(message)

    except ApiServiceError as e:
        print(f"Hata: {e}")

def main():
    init_db()

    while True:
        show_menu()
        choice = input("Seçiminiz: ").strip()

        if choice == "1":
            new_query()


        elif choice == "2":
            print("\n--- GÖRÜNTÜLEME MENÜSÜ ---")
            print("1. Favoriler")
            print("2. Sorgu Geçmişi")

            sub_choice = input("Seçiminiz: ").strip()

            if sub_choice == "1":
                favorites = list_favorites()

                if not favorites:
                    print("Henüz favori şehir bulunmuyor.")
                else:
                    print("\n--- FAVORİ ŞEHİRLER ---")
                    for i, favorite in enumerate(favorites, start=1):
                        print(
                            f"{i}. {favorite['city']} - "
                            f"{favorite.get('country', '')}"
                        )
                        print(f"   Not: {favorite.get('note', '')}")

            elif sub_choice == "2":
                history = list_history()

                if not history:
                    print("Henüz sorgu geçmişi bulunmuyor.")
                else:
                    print("\n--- SORGU GEÇMİŞİ ---")
                    for i, item in enumerate(history, start=1):
                        print(
                            f"{i}. {item['city']} - "
                            f"{item['temperature']} °C - "
                            f"{item['queried_at']}"
                        )

            else:
                print("Geçersiz seçim!")


        elif choice == "3":
            favorites = list_favorites()

            if not favorites:
                print("Silinecek favori bulunmuyor.")
            else:
                print("\n--- FAVORİLERİ SİL ---")

                for i, favorite in enumerate(favorites, start=1):
                    print(
                        f"{i}. {favorite['city']} - "
                        f"{favorite.get('country', '')}"
                    )

                try:
                    favorite_number = int(
                        input("Silmek istediğiniz favorinin numarası: ")
                    )

                    success, message = delete_favorite(favorite_number)
                    print(message)

                except ValueError:
                    print("Lütfen geçerli bir numara girin!")

        elif choice == "4":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim! Tekrar deneyin.")


if __name__ == "__main__":
    main()