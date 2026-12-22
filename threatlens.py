
# ThreatLens - Cyber Threat Pattern Analyzer
# Data Structures Project


# 2D List (Array)
# Columns: Device ID, Activity Count, Data MB, Failed Attempts

network_data = [
    ["D101", 45, 120, 1],
    ["D102", 110, 650, 7],
    ["D103", 30, 90, 0],
    ["D104", 85, 300, 2],
    ["D105", 130, 800, 9]
]


# Function 1: Display all records (Array Traversal)
def display_records():

    print("\n========== NETWORK RECORDS ==========")
    print("ID\tActivity\tData(MB)\tFailed Attempts")

    for record in network_data:
        print(record[0], "\t", record[1], "\t\t",
              record[2], "\t\t", record[3])


# Function 2: Analyze unusual activity
def analyze_activity():

    print("\nACTIVITY ANALYSIS ")

    for record in network_data:

        device_id = record[0]
        activity = record[1]
        data = record[2]
        failed = record[3]

        if activity >= 100 or data >= 500 or failed >= 5:
            print(device_id, " - Unusual Activity Detected")

        else:
            print(device_id, " - Normal Activity")


# Function 3: Linear Search
def search_device():

    search_id = input("\nEnter Device ID: ")

    for record in network_data:

        if record[0] == search_id:
            print("\nDevice Found!")
            print("Device ID:", record[0])
            print("Activity Count:", record[1])
            print("Data Transferred:", record[2], "MB")
            print("Failed Attempts:", record[3])
            return

    print("Device Not Found!")


# Function 4: Bubble Sort
def sort_records():

    n = len(network_data)

    for i in range(n):

        for j in range(0, n - i - 1):

            if network_data[j][1] < network_data[j + 1][1]:

                network_data[j], network_data[j + 1] = (
                    network_data[j + 1],
                    network_data[j]
                )

    print("\nRecords Sorted by Activity Count (Highest First).")
    display_records()


# Function 5: Add New Device
def add_device():

    device_id = input("\nEnter New Device ID: ")

    # Check if ID already exists
    for record in network_data:
        if record[0] == device_id:
            print("Device ID already exists!")
            return

    try:
        activity = int(input("Enter Activity Count: "))
        data = int(input("Enter Data Transferred (MB): "))
        failed = int(input("Enter Failed Attempts: "))

        if activity < 0 or data < 0 or failed < 0:
            print("Values cannot be negative!")
            return

        new_record = [device_id, activity, data, failed]

        network_data.append(new_record)

        print("New Device Added Successfully!")

    except ValueError:
        print("Please enter valid numbers!")


# Function 6: Update Device Record
def update_device():

    search_id = input("\nEnter Device ID to Update: ")

    for record in network_data:

        if record[0] == search_id:

            try:
                print("Enter New Values:")

                record[1] = int(input("New Activity Count: "))
                record[2] = int(input("New Data (MB): "))
                record[3] = int(input("New Failed Attempts: "))

                if record[1] < 0 or record[2] < 0 or record[3] < 0:
                    print("Values cannot be negative!")
                    return

                print("Record Updated Successfully!")
                return

            except ValueError:
                print("Please enter valid numbers!")
                return

    print("Device Not Found!")


# Main Menu
def main():

    while True:

        print("\n")
        print("====================================")
        print("       THREATLENS SYSTEM")
        print(" Cyber Threat Pattern Analyzer")
        print("====================================")

        print("1. Display Network Records")
        print("2. Analyze Activity")
        print("3. Search Device")
        print("4. Sort Records")
        print("5. Add New Device")
        print("6. Update Device Record")
        print("7. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            display_records()

        elif choice == "2":
            analyze_activity()

        elif choice == "3":
            search_device()

        elif choice == "4":
            sort_records()

        elif choice == "5":
            add_device()

        elif choice == "6":
            update_device()

        elif choice == "7":
            print("\nThank you for using ThreatLens!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# Start Program
main()
