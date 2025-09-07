import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

# Your OpenWeather API key
API_KEY = "8ba657d928fef1886214bb55e030cc27"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Function to fetch weather
def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", data["message"])
            return

        city_name = data["name"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        description = data["weather"][0]["description"].capitalize()
        icon_code = data["weather"][0]["icon"]

        # Update labels
        city_label.config(text=f"Weather in {city_name}")
        temp_label.config(text=f"🌡 Temperature: {temp}°C")
        feels_label.config(text=f"🤔 Feels Like: {feels_like}°C")
        humidity_label.config(text=f"💧 Humidity: {humidity}%")
        wind_label.config(text=f"🌬 Wind Speed: {wind} m/s")
        desc_label.config(text=f"☁ {description}")

        # Load weather icon
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        icon_data = Image.open(BytesIO(icon_response.content))
        icon_img = ImageTk.PhotoImage(icon_data)
        weather_icon.config(image=icon_img)
        weather_icon.image = icon_img

    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI Setup
root = tk.Tk()
root.title("🌦 Weather App")
root.geometry("400x500")
root.config(bg="#2c3e50")

title = tk.Label(root, text="🌍 Weather Forecast", font=("Arial", 18, "bold"), bg="#2c3e50", fg="white")
title.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 14), justify="center")
city_entry.pack(pady=10)

search_btn = tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather, bg="#3498db", fg="white")
search_btn.pack(pady=5)

city_label = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white")
city_label.pack(pady=10)

weather_icon = tk.Label(root, bg="#2c3e50")
weather_icon.pack()

temp_label = tk.Label(root, text="", font=("Arial", 14), bg="#2c3e50", fg="white")
temp_label.pack()

feels_label = tk.Label(root, text="", font=("Arial", 14), bg="#2c3e50", fg="white")
feels_label.pack()

humidity_label = tk.Label(root, text="", font=("Arial", 14), bg="#2c3e50", fg="white")
humidity_label.pack()

wind_label = tk.Label(root, text="", font=("Arial", 14), bg="#2c3e50", fg="white")
wind_label.pack()

desc_label = tk.Label(root, text="", font=("Arial", 14, "italic"), bg="#2c3e50", fg="white")
desc_label.pack(pady=10)

refresh_btn = tk.Button(root, text="🔄 Refresh", font=("Arial", 12), command=get_weather, bg="#27ae60", fg="white")
refresh_btn.pack(pady=10)

root.mainloop()
