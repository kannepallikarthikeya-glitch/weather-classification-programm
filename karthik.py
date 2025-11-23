def classify_temperature(temp):
    """Classify temperature as Cold, Moderate, or Hot"""
    if temp < 20:
        return "Cold"
    elif 20 <= temp <= 30:
        return "Moderate"
    else:
        return "Hot"


def classify_humidity(hum):
    """Classify humidity as Dry, Comfortable, or Humid"""
    if hum < 40:
        return "Dry"
    elif 40 <= hum <= 70:
        return "Comfortable"
    else:
        return "Humid"


def classify_wind(wind):
    """Classify wind speed"""
    if wind < 10:
        return "Low Wind"
    elif 10 <= wind <= 25:
        return "Moderate Wind"
    else:
        return "High Wind"


def overall_weather(temp, hum, wind):
    """Classify overall weather condition"""
    temp_class = classify_temperature(temp)
    hum_class = classify_humidity(hum)
    wind_class = classify_wind(wind)

    # Simple logic for final classification
    if temp_class == "Hot" and hum_class == "Humid":
        return "Very Uncomfortable Weather"
    elif temp_class == "Cold" and wind_class == "High Wind":
        return "Cold & Windy"
    elif temp_class == "Moderate" and hum_class == "Comfortable":
        return "Pleasant Weather"
    else:
        return "Normal Weather"


# ---------------------------
# Main Program Starts Here
# ---------------------------

print("---- WEATHER CLASSIFICATION SYSTEM ----")

temperature = float(input("Enter Temperature (°C): "))
humidity = float(input("Enter Humidity (%): "))
wind_speed = float(input("Enter Wind Speed (km/h): "))

temp_status = classify_temperature(temperature)
hum_status = classify_humidity(humidity)
wind_status = classify_wind(wind_speed)

final_status = overall_weather(temperature, humidity, wind_speed)

print("\n---- WEATHER REPORT ----")
print("Temperature Status :", temp_status)
print("Humidity Status    :", hum_status)
print("Wind Status        :", wind_status)
print("Overall Condition  :", final_status)

print("\nThank you for using Weather Classification System!")
