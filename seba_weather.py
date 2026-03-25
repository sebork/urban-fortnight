import requests
city = input("Podaj nazwę miasta: ")
units_system = "metric"  # metric = Celsius, imperial = Fahrenheit, standard = Kelvin
unit = "°C" if units_system == "metric" else "°F" if units_system == "imperial" else "K"
base_url = "http://api.openweathermap.org/data/2.5/weather?"
api_key = "f2f13fb2e2e98e6dcdb8d0730d4121ef"
complete_url = f"{base_url}q={city}&appid={api_key}&units={units_system}"
print(complete_url)
response = requests.get(complete_url)
response_code = response.status_code
data = response.json()
if response_code == 200:
    print(f"Udało się pobrać dane pogodowe dla {city}.")
    temperature = data["main"]["temp"]
    print(f"Temperatura: {temperature}{unit}")
else:
    print(f"Wystąpił bład!: {data['message']}")

input("Naciśnij Enter, aby zakończyć program.")




