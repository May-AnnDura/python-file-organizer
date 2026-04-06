import requests

api_key = "your_api_key_here"

city = "Cebu"

base_url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": city,
    "appid": api_key,
    "units": "metric"
}

response = requests.get(base_url, params=params)

data = response.json()

if response.status_code == 200:
    main = data["main"]
    
    temperature = main["temp"]
    
    humidity = main["humidity"]
    
    weather_description = data["weather"][0]["description"]
    
    print(f"Weather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {weather_description}")
    
else:
    print(f"Error fetching weather data: {data['message']}")
    print(data)