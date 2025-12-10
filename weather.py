from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()

def get_current_weather(city="Lagos"):
    request_url = (
        f'https://api.openweathermap.org/data/2.5/weather'
        f'?appid={os.getenv("API_KEY")}&q={city}&units=imperial'
    )
    
    weather_data = requests.get(request_url).json()
    return weather_data

if __name__ == "__main__":
    print('\n*** Get current weather condition\n')
    
    city = input("\n Please enter a city name: ")
    # check for empty string or string with ony spaces
    if not bool(city.strip()):
        city = "Miami city"
        

    weather_data = get_current_weather(city)
    
    print("\n")
    pprint(weather_data)
