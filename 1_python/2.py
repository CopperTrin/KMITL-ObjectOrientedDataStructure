print(" *** Wind classification ***")
wind_speed = float(input("Enter wind speed (km/h) : "))
wind_classification = "Breeze"

if wind_speed >= 209: wind_classification = "Super Typhoon"
elif wind_speed >= 102: wind_classification = "Typhoon"
elif wind_speed >= 56: wind_classification = "Tropical Storm"
elif wind_speed >= 52: wind_classification = "Depression"
    
print(f"Wind classification is {wind_classification}.")