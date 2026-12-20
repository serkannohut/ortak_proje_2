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

def print_weather(place: dict, weather: dict):
    print("\n" + "=" * 40)
    print(f"  Konum      : {place['name']}, {place.get('country', '')}")
    print(f"  Sıcaklık   : {weather['temperature']} °C")
    print(f"  Rüzgâr     : {weather['windspeed']} km/s")
    print("=" * 40 + "\n")


if __name__ == "__main__":
    while True:
        city_input = input("Hava durumunu öğrenmek istediğiniz şehri girin (çıkmak için 'q'): ").strip()
        if not city_input:
            continue
        if city_input.lower() in ("q", "çıkış", "exit"):
            print("Programdan çıkılıyor...")
            break

        try:
            place_info, current = get_weather(city_input)
            print_weather(place_info, current)
        except Exception as e:
            print(f"Hata oluştu veya şehir bulunamadı: {e}")
