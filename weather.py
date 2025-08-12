from tkinter import *
import tkinter as tk
from geopy.geocoders import Nominatim
from tkinter import ttk,messagebox
from timezonefinder import TimezoneFinder
from datetime import datetime
import requests
import pytz

root = Tk()
root.title("Weather App")
root.geometry("900x500")
root.resizable(False,False)
img=PhotoImage(file="weather logo.png")
root.iconphoto(False,img)

def getWeather():
    try:
        city=textfield.get()

        geolocator=Nominatim(user_agent="geoapiExercises")
        location=geolocator.geocode(city)
        obj=TimezoneFinder()
        result=obj.timezone_at(lng=location.longitude,lat=location.latitude)
        home=pytz.timezone(result)
        local_time = datetime.now(home)
        current_time = local_time.strftime("%I:%M %p")
        clock.config(text=current_time)
        name.config(text="CURRENT WEATHER")

        #weather
        api="https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=f96758bec3dbc3ac7a4cda42db457f5d"

        json_data=requests.get(api).json()
        condition=json_data["weather"][0]["main"]
        description=json_data["weather"][0]["description"]
        temp=int(json_data["main"]["temp"]-273.15)
        pressure=json_data["main"]["pressure"]
        humidity=json_data["main"]["humidity"]
        wind=json_data["wind"]["speed"]

        t.config(text=(temp,"°","C"))
        c.config(text=(condition,"|","FEELS","LIKE",temp,"°","C"))

        w.config(text=wind)
        h.config(text=humidity)
        d.config(text=description)
        p.config(text=pressure)

    except Exception as e:
        messagebox.showerror("Weather App","Invalid Entry")
        
#search box
Search_image = PhotoImage(file="weather search.png")
myImage = Label(image = Search_image)
myImage.place(x=20,y=20)

textfield = tk.Entry(root,justify="center",width=17,
                     font=("poppins 25 bold"),bg="#404040",
                     bd=0,fg="white")
textfield.place(x = 50,y = 40)
textfield.focus()

Search_Icon=PhotoImage(file="weather search_icon.png")
myIcon = Button(image = Search_Icon,borderwidth=0,
               cursor="hand2",bg="#404040",command=getWeather)
myIcon.place(x=400,y=34)

#logo
Logo_image=PhotoImage(file="weather logo.png")
myLogo = Label(image = Logo_image)
myLogo.place(x=150,y=100)

#Bottom box
Frame_image = PhotoImage(file="weather box.png")
myFrame = Label(image = Frame_image)
myFrame.pack(padx=5,pady=5,side=BOTTOM)

#time
name=Label(root,font=("arial 15 bold"))
name.place(x=30,y=100)

clock=Label(root,font=("Helvetica 20"))
clock.place(x=30,y=130)

#Label
label1 = Label(root,text="WIND",font=("Helvetica",15,"bold"),fg="white",bg="#1ab5ef")
label1.place(x=120,y=400)

label2 = Label(root,text="HUMIDITY",font=("Helvetica",15,"bold"),fg="white",bg="#1ab5ef")
label2.place(x=250,y=400)

label3 = Label(root,text="DESCRIPTION",font=("Helvetica",15,"bold"),fg="white",bg="#1ab5ef")
label3.place(x=430,y=400)

label4 = Label(root,text="PRESSURE",font=("Helvetica",15,"bold"),fg="white",bg="#1ab5ef")
label4.place(x=650,y=400)

t=Label(font=("arial 70 bold"),fg="#ee666d")    #temperature
t.place(x=400,y=150)

c=Label(font=("arial 15 bold"))                 #condition
c.place(x=400,y=250)

w=Label(text="...",font=("arial 20 bold"),bg="#1ab5ef") #Wind
w.place(x=120,y=430)

h=Label(text="...",font=("arial 20 bold"),bg="#1ab5ef") #humidity
h.place(x=250,y=430)

d=Label(text="...",font=("arial 20 bold"),bg="#1ab5ef") #Description
d.place(x=430,y=430)

p=Label(text="...",font=("arial 20 bold"),bg="#1ab5ef") #Pressure
p.place(x=650,y=430)

root.mainloop()
