temperature = int(input("Enter today's temperature "))

if temperature < 20:
    outfit = "jacket"
    print("It is cold today. ")
    print("Wear a", outfit)
else:
    outfit = "t-shirt"
    print("It is cold today. ")
    print("Wear a", outfit)

is_raining = input("Is it raining today? (yes/no): ")

if is_raining == "yes":
    print("Bring an umbrella! ")

wind_speed = int(input('Enter the wind speed in km/h'))

if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It is windy today.", outfit)
else:
    needs_windbrecker = "no"
    print("It is calm today.", outfit)

print("===== WEATHER OUTFIT PICKER =====")
print("Temperature:", temperature)
print("Outfit Chosen:", outfit)

print("Raining:", is_raining)

print("Windbreaker Needed:", needs_windbreaker)

print("===================================")
