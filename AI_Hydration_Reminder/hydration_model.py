def calculate_water_intake(age, weight, activity, temperature):
    """
    Calculates personalized daily water intake (liters).
    Formula base: 35ml per kg + adjustments
    """

    # Base requirement: 35ml per kg
    water_ml = weight * 35  

    # Adjust for activity
    if activity == "Sedentary":
        water_ml += 0
    elif activity == "Light":
        water_ml += 350  # ~1 glass
    elif activity == "Active":
        water_ml += 700  # ~2–3 glasses
    elif activity == "Very Active":
        water_ml += 1000 # ~4 glasses

    # Adjust for hot weather
    if temperature >= 30:
        water_ml += 500  # add 0.5L for hot days

    # Convert ml → liters
    return round(water_ml / 1000, 2)


def calculate_reminder_intervals(total_liters):
    """
    Splits total intake into reminders of 250ml glasses.
    Returns frequency in minutes.
    """
    glasses = total_liters * 1000 / 250  # no. of glasses
    minutes_per_glass = int(16 * 60 / glasses)  # spread across 16 waking hours
    return glasses, minutes_per_glass
