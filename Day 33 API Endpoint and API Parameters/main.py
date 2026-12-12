import requests 
from datetime import datetime



My_lat = 0
My_lng = 0

# responce = requests.get(url = "http://api.open-notify.org/iss-now.json")
# data = responce.json()

# longitude = data["iss_position"]["longitude"]
# latitude = data["iss_position"]["latitude"]

# iss_position = (longitude , latitude)
# print(iss_position)

parameters = {
    "lat" : My_lat,
    "lng" : My_lng,
    "formatted" : 0
}

response = requests.get(url = "https://api.sunrise-sunset.org/json" , params=parameters)
response.raise_for_status()
data = response.json()

sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]

print(sunrise)
print(sunset)
print(datetime.now())