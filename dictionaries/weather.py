import requests

city= 'Nairobi'
url = 'http://api.weatherapi.com/v1/current.json?key=02aa3838069f4968ab8100018262602&q='+city+'&aqi=no'
response = requests.get(url)
weather_json = response.json()

temp= weather_json.get('current').get('temp_f')
description = weather_json.get('current').get('condition').get('text')

print("Today's weather in", city, "is", description, "and", temp,"degrees")
