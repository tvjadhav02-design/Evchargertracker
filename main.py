
# ==========================================
# CHARGETRACK - EV CHARGING STATION USAGE
# ==========================================

# List of charging stations
stations = [
    "Station 1 - Mumbai",
    "Station 2 - Thane",
    "Station 3 - Pune"
]

# Electricity price per unit
price_per_unit = 15

# Store charging records
charging_records = []


# Function to display stations
def display_stations():
    print("\n----- AVAILABLE CHARGING STATIONS -----")

    for station in stations:
        print(station)


# Function to add a charging record
def add_charging_record():

    print("\n----- NEW CHARGING SESSION -----")

    customer_name = input("Enter customer name: ")
    vehicle_number = input("Enter vehicle number: ")

    display_stations()

    station_choice = int(input("Select station (1-3): "))

    if station_choice < 1 or station_choice > 3:
        print("Invalid station selection!")
        return

    units = float(input("Enter electricity consumed (kWh): "))

    if units <= 0:
        print("Please enter a valid electricity amount!")
        return

    # Calculate charging cost
    total_cost = units * price_per_unit

    # Store details in dictionary
    record = {
        "Customer": customer_name,
        "Vehicle": vehicle_number,
        "Station": stations[station_choice - 1],
        "Units": units,
        "Cost": total_cost
    }

    charging_records.append(record)

    print("\nCharging session completed!")
    print("Total Electricity:", units, "kWh")
    print("Total Cost: Rs.", total_cost)


# Function to display all records
def display_records():

    print("\n----- CHARGING RECORDS -----")

    if len(charging_records) == 0:
        print("No charging records available.")

    else:
        for record in charging_records:
            print("\nCustomer:", record["Customer"])
            print("Vehicle:", record["Vehicle"])
            print("Station:", record["Station"])
            print("Electricity:", record["Units"], "kWh")
            print("Total Cost: Rs.", record["Cost"])


# Function to display usage summary
def usage_summary():

    total_units = 0
    total_revenue = 0

    for record in charging_records:
        total_units += record["Units"]
        total_revenue += record["Cost"]

    print("\n----- USAGE SUMMARY -----")
    print("Total Charging Sessions:", len(charging_records))
    print("Total Electricity Used:", total_units, "kWh")
    print("Total Revenue: Rs.", total_revenue)


# Main menu
while True:

    print("\n================================")
    print("       CHARGETRACK SYSTEM")
    print("================================")
    print("1. View Charging Stations")
    print("2. Add Charging Session")
    print("3. View Charging Records")
    print("4. View Usage Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_stations()

    elif choice == "2":
        add_charging_record()

    elif choice == "3":
        display_records()

    elif choice == "4":
        usage_summary()

    elif choice == "5":
        print("Thank you for using ChargeTrack!")
        break

    else:
        print("Invalid choice! Please try again.")
