from tkinter import *
from tkinter import ttk
import requests
from tkinter import messagebox


def data_get():
    city = city_name.get()
    try:
        # API request
        data = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=bb0bb43d5da35c02cb4ff07de229591e"
        ).json()

        if data.get("cod") != 200:
            messagebox.showerror("Error", data.get("message", "City not found"))
            return

        # Update labels
        country_label1.config(text=data["sys"]["country"])
        W_label1.config(text=data["weather"][0]["main"])
        Wb_label1.config(text=data["weather"][0]["description"].title())
        temp_label1.config(text=str(int(data["main"]["temp"] - 273.15)) + " °C")
        per_label1.config(text=str(data["main"]["pressure"]) + " hPa")

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong!\n{e}")


win = Tk()
win.title("Wscube Tech Weather App")
win.config(bg="blue")
win.geometry("500x640")

name_label = Label(
    win, text="Wscube Weather App", font=("Times New Roman", 30, "bold")
)
name_label.place(x=25, y=50, height=50, width=450)

city_name = StringVar()

list_name = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
    "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jammu and Kashmir",
    "Jharkhand", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra",
    "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
    "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal",
    "Andaman and Nicobar Islands", "Chandigarh", "Dadra and Nagar Haveli",
    "Daman and Diu", "Lakshadweep", "National Capital Territory of Delhi",
    "Puducherry"
]

com = ttk.Combobox(
    win, values=list_name, font=("Times New Roman", 20, "bold"), textvariable=city_name
)
com.place(x=25, y=120, height=50, width=450)

# Country
country_label = Label(win, text="Country", font=("Times New Roman", 20))
country_label.place(x=25, y=200, height=50, width=210)

country_label1 = Label(win, text="", font=("Times New Roman", 20))
country_label1.place(x=250, y=200, height=50, width=210)

# Weather
W_label = Label(win, text="Weather Climate", font=("Times New Roman", 20))
W_label.place(x=25, y=270, height=50, width=210)

W_label1 = Label(win, text="", font=("Times New Roman", 20))
W_label1.place(x=250, y=270, height=50, width=210)

# Description
Wb_label = Label(win, text="Description", font=("Times New Roman", 16))
Wb_label.place(x=25, y=340, height=50, width=210)

Wb_label1 = Label(win, text="", font=("Times New Roman", 17))
Wb_label1.place(x=250, y=340, height=50, width=210)

# Temperature
temp_label = Label(win, text="Temperature", font=("Times New Roman", 20))
temp_label.place(x=25, y=410, height=50, width=210)

temp_label1 = Label(win, text="", font=("Times New Roman", 20))
temp_label1.place(x=250, y=410, height=50, width=210)

# Pressure
per_label = Label(win, text="Pressure", font=("Times New Roman", 20))
per_label.place(x=25, y=480, height=50, width=210)

per_label1 = Label(win, text="", font=("Times New Roman", 20))
per_label1.place(x=250, y=480, height=50, width=210)

# Button
done_button = Button(
    win, text="Done", font=("Times New Roman", 20, "bold"), command=data_get
)
done_button.place(y=560, height=50, width=100, x=200)

win.mainloop()

