import requests
import json

# WeatherAPI key
WEATHER_API_KEY = '9607b1ffa3be427a99b04009252009' 

def get_weather(city):
    URL = 'http://api.weatherapi.com/v1/current.json?key=' + WEATHER_API_KEY + '&q=' + city #the request URL with base endpoint, key, and city
    
    response = requests.get(URL) #making request to fetch weather dataj
    
    if response.status_code == 200:
        print ("Status 200: OK")

        data = json.loads(response.text) #parse JSON data into dict
        current_temp = data['current']['temp_f'] #next 10 lines extracting all the info from the dict
        feels_like = data['current']['feelslike_f']
        condition = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind_speed= data['current']['wind_mph']
        wind_direction = data['current']['wind_dir']
        atmospheric_pressure = data['current']['pressure_mb']
        UV_index = data['current']['uv']
        cloud_cover = data['current']['cloud']
        visibility = data['current']['vis_miles']

        print(f"Weather data for {city}...") #displaying all the information extracted above
        print(f"Temperature: {current_temp}°F (Feels like: {feels_like}°F)")
        print(f"Condition: {condition}")
        print(f"Humidity: {humidity}%")
        print(f"Wind: {wind_speed} mph, Direction: {wind_direction}")
        print(f"Pressure: {atmospheric_pressure} mb")
        print(f"UV Index: {UV_index}")
        print(f"Cloud Cover: {cloud_cover}%")
        print(f"Visibility: {visibility} miles")

    else:
        print(f"Error: {response.status_code}. Something went wrong.")
        if response.status_code == 400: #Status code error messages based on WeatherAPI documentation: https://www.weatherapi.com/docs/
            print("Bad request. No location found/did not provide location or invalid URL.")
        elif response.status_code == 401:
            print("Unauthorized. Invalid API key.")
        elif response.status_code == 403:
            print("Forbidden. API key has been disabled or has exceeded quota.")
        elif response.status_code == 404:
            print("Not found. Requested resource not found.")


if __name__ == '__main__':
    city = input("Input a city name: ") # get user input
    get_weather(city) #call the func. with user input
