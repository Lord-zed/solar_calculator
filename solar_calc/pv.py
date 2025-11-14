import math

# Function for PV array sizing
def pv_array_size(total_load_wh, psh, derating=0.8):
    
    if psh is None or psh <= 0:
        raise ValueError("PSH (Peak Sun Hours) must be provided and greater than zero.")
    return (total_load_wh) / (psh * derating)


# creating a function for getting user's PSH from location input
def get_psh_for_state():
    
    north_west = ["jigawa", "kaduna", "kano", "katsina", "kebbi", "sokoto", "zamfara"]
    north_east = ["adamawa", "bauchi", "borno", "gombe", "taraba", "yobe"]
    north_central = ["benue", "fct", "kogi", "kwara", "nasarawa", "niger", "plateau"]
    south_west = ["ekiti", "lagos", "ogun", "ondo", "osun", "oyo"]
    south_east = ["abia", "anambra", "ebonyi", "enugu", "imo"]
    south_south = ["delta", "edo", "rivers", "cross river", "bayelsa", "akwa ibom"]

    while True:
        state = input("Enter your state (e.g., Lagos, Kano, Enugu): ").strip().lower()

        if state in north_west or state in north_east or state in north_central:
            print("Your region has an average of 7 hours of PSH.")
            return 7.0
        elif state in south_west or state in south_east or state in south_south:
            print("Your region has an average of 5 hours of PSH.")
            return 5.0
        else:
            print(" Invalid state name. Please enter a valid Nigerian state.\n")
