cold_limit = 60
new_temperature = int(input("What is the temperature outside? "))

if new_temperature <= cold_limit:
    print("Weather is too cold, stay inside!")
else:
    print("Weather is warm, you can go outside")

