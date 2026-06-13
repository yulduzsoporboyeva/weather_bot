# API (Application Programming Interface)
# Request (so'rov) # Response(javob)
# JSON (JavaScript Object Notation)
# HTTP METHODS : get(olmoq) ; post(yubormoq); put/patch(yangilash); delete(o'chirish) 
# API TURLARI:
# 1. Public(ommaviy) APIs
# 2. Private(maxfiy, shaxsiy) APIs
# 3. Hamkorlik APIs

#Requests library
import requests
city_name = input("Xohlagan shaharingiz nomini kiriting: ")
API_KEY = '02fc276cd59f04197ec0dcb3d667324f'
#Make a GET request
response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&units=metric&appid={API_KEY}") 
if response.status_code == 200:
    data = response.json()['main']['temp']
    print(f"Bugun {city_name}da {data} gradus ob-havo")
    # print(response.json())
else:
    print(f"Error: {response.status_code}")