import requests
import tkinter as tk
from datetime import datetime


api_key = "dc8f191606bd69360acfcb85f3ec96ca"

def save_history(city,temp,condition):
  with open("history.txt","a") as f:
            f.write(f"{datetime.now()} | {city} | {temp}°C | {condition}\n")


def get_weather():
  city = city_entry.get()

  url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
  
  res = requests.get(url)
  data = res.json()
  
  
  temp = data["main"]["temp"]
  humidity = data["main"]["humidity"]
  wind = data["wind"]["speed"]
  condition = data["weather"][0]["description"]


  result_label.config(
    text = f"""
City :{city}
Temperature: {temp} °C
Humidity: {humidity} %
Wind Speed: {wind} m/s
Condition: {condition}
"""
)
  save_history(city,temp,condition)



app = tk.Tk()
app.title("Weather App")
app.geometry("450x350")

tk.Label(app,text = "Weather App",font= ("Arial",18)).pack(pady=10)
  

city_entry = tk.Entry(app,font=("arial",14))
city_entry.pack(pady = 10)
tk.Button(app,text="Get Weather", command=get_weather).pack()

result_label = tk.Label(app, font=("Arial",12))
result_label.pack(pady=10)

app.mainloop()
