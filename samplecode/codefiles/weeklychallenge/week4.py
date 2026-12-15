import weather

def check_weather(city, day):
    data = str(weather.get_weather(city, day))
    max_temp = data.split("'max_temp': ")[1].split(",")[0]
    return(max_temp)

'''
Using the function above complete the code below to tell the user 
what the temperature will be today in your home town.

For an R2 tell the user if they will need gloves and a coat, 
just a coat or sun cream. 
'''

temperature = check_weather("Swindon, United Kingdom", "2002-10-14")

print(temperature)
