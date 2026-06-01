import requests

API_KEY = "47e0015dfb902a467ae60f0c327da1dc"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)

    data = response.json()

    if data["cod"] != 200:
        print("Invalid city name.")
    else:
        city_name = data["name"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        print("\nWeather Information")
        print("---------------------")
        print(f"City: {city_name}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {condition}")

except requests.exceptions.RequestException:
    print("Network error occurred.")