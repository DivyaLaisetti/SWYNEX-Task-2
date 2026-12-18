import csv


def read_sensor_data(filename):
    sensor_data = []

    with open(filename, 'r') as file:
        reader = csv.DictReader(file)

        for row in reader:
            sensor_data.append(row)

    return sensor_data


def check_threshold(value, threshold):
    if value >= threshold:
        return "ALERT"
    else:
        return "NORMAL"


def process_sensor_data(data):

    results = []
    rejected = 0

    for row in data:

        try:
            value = float(row["value"])
            threshold = float(row["threshold"])

            if value < 0 or threshold < 0:
                raise ValueError("Negative value not allowed")

            state = check_threshold(value, threshold)

            row["simulated_status"] = state
            results.append(row)

        except (ValueError, KeyError):
            rejected += 1
            print("Invalid record rejected:", row["sample_id"])

    print("Valid records:", len(results))
    print("Rejected records:", rejected)

    return results

def save_sensor_data(filename, results):
    if not results:
        print("No sensor records to save.")
        return

    fieldnames = results[0].keys()

    with open(filename, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("Output file created successfully!")


def main():
    input_file = "practice-data.csv"
    output_file = "simulated-output.csv"

    print("Starting Sensor Monitoring Simulator")

    try:
        data = read_sensor_data(input_file)
        print("Total records:", len(data))

        results = process_sensor_data(data)
        save_sensor_data(output_file, results)

        print("Simulation completed!")

    except FileNotFoundError:
        print("Error: Input CSV file not found.")

    except (ValueError, KeyError) as error:
        print("Error in input data:", error)


if __name__ == "__main__":
    main()
