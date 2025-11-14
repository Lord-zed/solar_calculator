import math

# Function for daily energy consumption
def daily_energy(power_watt, hours_per_day, qty=1):
    
    return power_watt * hours_per_day * qty


# Function for total daily energy from all appliances
def total_energy(appliances):
    
    return sum(daily_energy(a['power'], a['hours'], a['qty']) for a in appliances)


# Function for total connected load
def total_connected_load(appliances):
    
    return sum(a['power'] * a['qty'] for a in appliances)


# Function for charge controller sizing
def charge_controller_a(pv_power_w, system_voltage=24.0, safety_factor=1.25):
    
    return (pv_power_w / system_voltage) * safety_factor


# function to assign voltage base on load audit or user specification:
def choose_system_voltage(total_daily_energy_wh):
    prompt = (
        "Enter desired system voltage (12, 24, 48). "
        "Press Enter to auto-select based on total daily energy: "
    )
    while True:
        user_input = input(prompt).strip()
        if user_input == "":
            # auto-assign based on daily energy thresholds
            if total_daily_energy_wh <= 2000:
                chosen = 12
            elif total_daily_energy_wh <= 5000:
                chosen = 24
            else:
                chosen = 48
            print(f"Auto-selected system voltage: {chosen} V (based on total daily energy {total_daily_energy_wh:.1f} Wh)\n")
            return float(chosen)
        else:
            try:
                v = int(user_input)
                if v in (12, 24, 48):
                    print(f"Selected system voltage: {v} V\n")
                    return float(v)
                else:
                    print("Invalid choice. Please enter 12, 24, or 48 (or press Enter to auto-select).\n")
            except ValueError:
                print("Invalid input. Enter a number (12, 24, or 48) or press Enter to auto-select.\n")

