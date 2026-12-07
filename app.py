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



import requests


def get_weather(city: str):
    if not city:
        raise ValueError("Lütfen bir şehir adı girin (boş bırakılamaz).")

    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=tr"
    geo_response = requests.get(geo_url, timeout=10)
    geo_response.raise_for_status()
    geo_data = geo_response.json()

    results = geo_data.get("results")
    if not results:
        raise LookupError(f"'{city}' için konum bulunamadı. Lütfen geçerli bir şehir adı girin.")

    place = results[0]

    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={place['latitude']}&longitude={place['longitude']}&current_weather=true"
    )
    weather_response = requests.get(weather_url, timeout=10)
    weather_response.raise_for_status()
    weather_data = weather_response.json().get("current_weather")

    if not weather_data:
        raise LookupError("Seçilen konum için güncel hava durumu verisi alınamadı.")

    return place, weather_data


def print_weather(place: dict, weather: dict):
    print("\n" + "=" * 40)
    print(f"  Konum      : {place['name']}, {place.get('country', '')}")
    print(f"  Sıcaklık   : {weather['temperature']} °C")
    print(f"  Rüzgâr     : {weather['windspeed']} km/s")
    print("=" * 40 + "\n")


if __name__ == "__main__":
    city_input = input("Hava durumunu öğrenmek istediğiniz şehri girin: ").strip()

    try:
        place_info, current = get_weather(city_input)
        print_weather(place_info, current)
    except ValueError as e:
        print(f"\nUyarı: {e}\n")
    except LookupError as e:
        print(f"\nBulunamadı: {e}\n")
    except requests.exceptions.Timeout:
        print("\nBağlantı zaman aşımına uğradı. Sunucu geç yanıt verdi, lütfen tekrar deneyin.\n")
    except requests.exceptions.ConnectionError:
        print("\nİnternet bağlantısı kurulamadı. Lütfen ağ bağlantınızı kontrol edin.\n")
    except requests.exceptions.HTTPError:
        print("\nHava durumu servisinden beklenmeyen bir sunucu hatası döndü.\n")
    except requests.exceptions.RequestException:
        print("\nİstek sırasında bir ağ hatası oluştu. Lütfen tekrar deneyin.\n")
    except Exception:
        print("\nBeklenmeyen bir hata oluştu. Lütfen girdinizi kontrol edip tekrar deneyin.\n")