
from flask import Flask, render_template, request

app = Flask(__name__)

# 2D List: Device ID, Activity Count, Data MB, Failed Attempts
network_data = [
    ["D101", 45, 120, 1],
    ["D102", 110, 650, 7],
    ["D103", 30, 90, 0],
    ["D104", 85, 300, 2],
    ["D105", 130, 800, 9]
]


# Analyze device activity
def analyze_activity(record):
    if record[1] >= 100 or record[2] >= 500 or record[3] >= 5:
        return "Unusual"
    return "Normal"


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    message = ""
    search_result = None

    if request.method == "POST":

        action = request.form.get("action")

        # Add new device
        if action == "add":
            device_id = request.form.get("device_id", "").strip().upper()

            try:
                activity = int(request.form.get("activity", ""))
                data = int(request.form.get("data", ""))
                failed = int(request.form.get("failed", ""))

                if not device_id:
                    message = "Please enter a Device ID."

                elif any(r[0] == device_id for r in network_data):
                    message = "Device ID already exists."

                elif min(activity, data, failed) < 0:
                    message = "Values cannot be negative."

                else:
                    network_data.append(
                        [device_id, activity, data, failed]
                    )
                    message = "Device added successfully!"

            except ValueError:
                message = "Please enter valid numbers."

        # Linear Search
        elif action == "search":
            search_id = request.form.get("search_id", "").strip().upper()

            for record in network_data:
                if record[0] == search_id:
                    search_result = record
                    break

            if search_result is None:
                message = "Device not found."

        # Bubble Sort (highest activity first)
        elif action == "sort":

            n = len(network_data)

            for i in range(n):
                for j in range(n - i - 1):

                    if network_data[j][1] < network_data[j + 1][1]:
                        network_data[j], network_data[j + 1] = (
                            network_data[j + 1],
                            network_data[j]
                        )

            message = "Records sorted successfully!"

        # Update device
        elif action == "update":
            device_id = request.form.get("device_id", "").strip().upper()

            try:
                activity = int(request.form.get("activity", ""))
                data = int(request.form.get("data", ""))
                failed = int(request.form.get("failed", ""))

                if min(activity, data, failed) < 0:
                    message = "Values cannot be negative."

                else:
                    for record in network_data:
                        if record[0] == device_id:
                            record[1] = activity
                            record[2] = data
                            record[3] = failed
                            message = "Device updated successfully!"
                            break
                    else:
                        message = "Device not found."

            except ValueError:
                message = "Please enter valid numbers."

    # Array Traversal: analyze every device
    for record in network_data:
        record_status = analyze_activity(record)
        record.append(record_status)

    total_devices = len(network_data)
    unusual_devices = sum(
        1 for record in network_data
        if record[4] == "Unusual"
    )
    normal_devices = total_devices - unusual_devices

    return render_template(
        "index.html",
        records=network_data,
        total=total_devices,
        unusual=unusual_devices,
        normal=normal_devices,
        message=message,
        search_result=search_result
    )


if __name__ == "__main__":
    app.run(debug=True)
