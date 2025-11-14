


# main.py
import math
import sys
from utils import daily_energy, total_energy, total_connected_load, charge_controller_a, choose_system_voltage
from pv import pv_array_size, get_psh_for_state
from battery import battery_bank_ah, get_autonomy_days

# Appliance menu input function
def get_client_appliances():
    
    client_appliances = []

    def prompt_appliance_details(default=None):
        
        while True:
            if default:
                name = input(f"Enter appliance name [{default['name']}]: ").strip()
                name = name if name else default['name']
            else:
                name = input("Enter appliance name: ").strip()
            if not name:
                print("Please enter a valid appliance name.\n")
                continue

            try:
                if default:
                    power_raw = input(f"Power rating of {name} in watts [{default['power']}]: ").strip()
                    power = float(power_raw) if power_raw != "" else default['power']
                    hours_raw = input(f"Hours of usage per day for {name} [{default['hours']}]: ").strip()
                    hours = float(hours_raw) if hours_raw != "" else default['hours']
                    qty_raw = input(f"Number of {name}s [{default['qty']}]: ").strip()
                    qty = int(qty_raw) if qty_raw != "" else default['qty']
                else:
                    power = float(input(f"Power rating of {name} in watts: ").strip())
                    hours = float(input(f"Hours of usage per day for {name}: ").strip())
                    qty = int(input(f"Number of {name}s: ").strip())

                if power <= 0 or hours < 0 or qty <= 0:
                    print("Please enter positive numbers for power and quantity, and non-negative for hours.\n")
                    continue
            except ValueError:
                print("Invalid input! Please enter numeric values for power, hours, and quantity.\n")
                continue

            return {"name": name, "power": power, "hours": hours, "qty": qty}

    
    while True:
        print("\n=== APPLIANCE ENTRY MENU ===")
        print("1) Add appliance")
        print("2) Exit")
        choice = input("Choose an option (1 or 2): ").strip()
        if choice == "2":
            print("Exiting. No appliances were entered.\n")
            return []  # caller will end program
        elif choice == "1":
            app = prompt_appliance_details()
            client_appliances.append(app)
            print(f" Added: {app['qty']} x {app['name']} ({app['power']}W each, {app['hours']} hrs/day)\n")
            break
        else:
            print("Invalid selection. Please enter 1 or 2.\n")

    
    while True:
        print("\n=== APPLIANCE OPTIONS ===")
        print("1) Add appliance")
        print("2) Remove appliance")
        print("3) Edit appliance")
        print("4) Exit")
        print("5) Done")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            app = prompt_appliance_details()
            client_appliances.append(app)
            print(f" Added: {app['qty']} x {app['name']} ({app['power']}W each, {app['hours']} hrs/day)\n")
            continue

        elif choice == "2":
            # Remove appliance
            if not client_appliances:
                print("No appliances to remove.\n")
                continue
            print("\nCurrent appliances:")
            for idx, a in enumerate(client_appliances, start=1):
                print(f"{idx}) {a['qty']} x {a['name']} ({a['power']}W, {a['hours']}h/day)")
            try:
                rem_raw = input("Enter the number of the appliance to remove (or press Enter to cancel): ").strip()
                if rem_raw == "":
                    print("Removal cancelled.\n")
                    continue
                rem_idx = int(rem_raw)
                if 1 <= rem_idx <= len(client_appliances):
                    removed = client_appliances.pop(rem_idx - 1)
                    print(f"Removed: {removed['qty']} x {removed['name']}.\n")
                    if not client_appliances:
                        
                        print("No appliances left. Returning to initial menu.\n")
                        return get_client_appliances()
                else:
                    print("Invalid index. Please choose a valid appliance number.\n")
            except ValueError:
                print("Invalid input. Please enter a numeric index.\n")
            continue

        elif choice == "3":
            # Edit appliance
            if not client_appliances:
                print("No appliances to edit.\n")
                continue
            print("\nCurrent appliances:")
            for idx, a in enumerate(client_appliances, start=1):
                print(f"{idx}) {a['qty']} x {a['name']} ({a['power']}W, {a['hours']}h/day)")
            try:
                edit_raw = input("Enter the number of the appliance to edit (or press Enter to cancel): ").strip()
                if edit_raw == "":
                    print("Edit cancelled.\n")
                    continue
                edit_idx = int(edit_raw)
                if 1 <= edit_idx <= len(client_appliances):
                    current = client_appliances[edit_idx - 1]
                    print(f"Editing appliance #{edit_idx}: {current['qty']} x {current['name']}")
                    updated = prompt_appliance_details(default=current)
                    client_appliances[edit_idx - 1] = updated
                    print(f"Updated: {updated['qty']} x {updated['name']} ({updated['power']}W each, {updated['hours']} hrs/day)\n")
                else:
                    print("Invalid index. Please choose a valid appliance number.\n")
            except ValueError:
                print("Invalid input. Please enter a numeric index.\n")
            continue

        elif choice == "4":
            print("Exiting program by user choice.\n")
            return []  

        elif choice == "5":
            print("Input complete. Proceeding to calculations.\n")
            return client_appliances

        else:
            print("Invalid selection. Please choose 1, 2, 3, 4, or 5.\n")


# load audit calculation function
def calculate_load_audit(client_appliances, psh, autonomy_days, system_voltage):
    total_wh = total_energy(client_appliances)
    total_w = total_connected_load(client_appliances)

    # Solar design parameters
    DERATING = 0.8
    DOD = 0.5
    BATT_EFF = 0.9
    PANEL_W = 350.0

    # Compute solar system components
    pv_w = pv_array_size(total_wh, psh=psh, derating=DERATING)
    panels_needed = math.ceil(pv_w / PANEL_W)
    batt_ah = battery_bank_ah(total_wh, autonomy_days, system_voltage, DOD, BATT_EFF)
    controller_a = charge_controller_a(pv_w, system_voltage, safety_factor=1.25)

    # report output
    print("\n=== CLIENT LOAD AUDIT REPORT ===")
    print("\nAppliances:")
    for a in client_appliances:
        energy = daily_energy(a['power'], a['hours'], a['qty'])
        print(f" - {a['qty']} x {a['name']} ({a['power']}W, {a['hours']}h/day) → {energy:.1f} Wh/day")

    print(f"\nTotal daily energy: {total_wh:.1f} Wh/day ({total_wh/1000:.3f} kWh/day)")
    print(f"Total connected load (instantaneous if all ON): {total_w:.1f} W")
    print(f"\nUsed PSH (based on location): {psh:.1f} h")
    print('\n==== SOLAR SYSTEM SIZING ====')
    print(f"\nRecommended PV Array Size: {pv_w:.1f} W")
    print(f"Suggested PV Modules ({PANEL_W} W each): {panels_needed} modules ({panels_needed * PANEL_W} W nominal)")

    print(f"\nRecommended Battery Bank: {batt_ah:.1f} Ah   {system_voltage:.1f} V (for {autonomy_days} day(s) autonomy)")
    print(f"Recommended Charge Controller: {controller_a:.1f} A (choose nearest standard model)")


# 
def run_load_audit():
    psh = get_psh_for_state()  
    autonomy_days = get_autonomy_days()  
    client_appliances = get_client_appliances()
    if not client_appliances:
        return

    # determine total connected load then ask/auto-assign system voltage
    total_w = total_connected_load(client_appliances)
    system_voltage = choose_system_voltage(total_w)

    calculate_load_audit(client_appliances, psh, autonomy_days, system_voltage)


if __name__ == "__main__":
    run_load_audit()

