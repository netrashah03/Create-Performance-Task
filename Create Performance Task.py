#Activity & Outfit Recommender
#AP CSP - Create Task

import tkinter as tk
from tkinter import ttk

#data abstraction (list)
activity_data = [
    {"weather": "sunny", "time": "morning", "location": "outdoor",
      "activity": "Go for a hike", "clothes": "T-shirt and shorts"},

    {"weather": "sunny", "time": "afternoon", "location": "outdoor",
      "activity": "Have a picnic", "clothes": "light shirt and sunglasses"},

    {"weather": "rainy", "time": "afternoon", "location": "indoor",
      "activity": "Visit a museum", "clothes": "Light jacket and jeans"},

    {"weather": "rainy", "time": "night", "location": "indoor", 
      "activity": "Watch a movie at home", "clothes": "sweatshirts and sweatpants"},

    {"weather": "cold", "time": "morning", "location": "indoor", 
      "activity": "Read a book with hot chocolate", "clothes": "Sweater and warm socks"},

    {"weather": "cold", "time": "night", "location": "outdoor", 
      "activity": "Look at the stars", "clothes": "Heavy coat and gloves"}
]

#Student-developed procedure --> Includes sequencing, selection, and iteration

def recommend(weather_input, time_input, location_input):
    exact_matches = []
    partial_matches = []

    # 1. Iterate through the entire list to find all matches
    for item in activity_data:
        # Check for exact match
        if (item["weather"] == weather_input and
            item["time"] == time_input and
            item["location"] == location_input):
            exact_matches.append(item)

        # Check for partial match (same weather only)
        elif item["weather"] == weather_input:
            partial_matches.append(item)
    
    # 2. AFTER the loop finishes, choose what to return
    if len(exact_matches) > 0:
        return exact_matches
    else:
        return partial_matches
    
#GUI Function (calls student-developed procedure)

def generate_recommendation():
    
    weather = weather_var.get()
    time_of_day = time_var.get()
    location = location_var.get()
 
    results = recommend(weather, time_of_day, location)

    output_text.delete("1.0", tk.END)

    if len(results) > 0:
        for item in results:
            output_text.insert(tk.END,"Activity: " + item["activity"] + 
                           "\nClothing: " + item["clothes"] + "\n\n")
    else:
        output_text.insert(tk.END, "No recommendations available.")
        
#GUI Setup
#create window
window = tk.Tk()
window.title("Activity & Outfit Recommender")
window.geometry("500x420")
window.configure(bg="#eef3f7")


# TITLE
tk.Label(window, text="Activity & Outfit Recommender",
         font=("Arial", 16, "bold"),
         bg="#eef3f7").pack(pady=10)


# VARIABLES
weather_var = tk.StringVar(value="sunny")
time_var = tk.StringVar(value="morning")
location_var = tk.StringVar(value="indoor")


# DROPDOWNS
tk.Label(window, text="Weather:", bg="#eef3f7").pack()
ttk.Combobox(window, textvariable=weather_var,
             values=["sunny", "rainy", "cold"],
             state="readonly").pack(pady=5)

tk.Label(window, text="Time of Day:", bg="#eef3f7").pack()
ttk.Combobox(window, textvariable=time_var,
             values=["morning", "afternoon", "night"],
             state="readonly").pack(pady=5)

tk.Label(window, text="Indoor or Outdoor:", bg="#eef3f7").pack()
ttk.Combobox(window, textvariable=location_var,
             values=["indoor", "outdoor"],
             state="readonly").pack(pady=5)


# BUTTON
tk.Button(window, text="Get Recommendation",
          command=generate_recommendation).pack(pady=15)


# OUTPUT BOX
output_text = tk.Text(window, height=8, width=55)
output_text.pack(pady=10)


# RUN GUI
window.mainloop()
