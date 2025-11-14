import math

# Function for battery bank sizing
def battery_bank_ah(total_load_wh, autonomy_days=2.0, system_voltage=24.0, dod=0.5, battery_efficiency=0.9):
    
    usable_energy = total_load_wh * autonomy_days
    required_wh = usable_energy / (dod * battery_efficiency)
    return required_wh / system_voltage


# function for day of autonomy input
def get_autonomy_days():
    
    while True:
        user_input = input("Enter desired battery autonomy days (default is 1 day): ").strip()
        if user_input == "":
            print("Using default autonomy of 1 day.\n")
            return 1.0
        try:
            autonomy_days = float(user_input)
            if autonomy_days <= 0:
                print("Autonomy days must be greater than zero.\n")
                continue
            return autonomy_days
        except ValueError:
            print("Invalid input! Please enter a numeric value (e.g., 2) or press Enter for default (1).")
