"""importing moduls as well as python inbuilt modules"""

import csv


from src.exceptions.custom_exceptions import InvalidTelemetryError
from src.models.telemetry import TelemetryReading


class DataHandler:
    """This class handles data reading,and processing data from csv files"""

    def __init__(self,csv_file_path):
        self.csv_file_path = csv_file_path
        self.telemetry_readings = []

    def convert_row_to_telemetry(self, row):
        """This method converts CSV rows into TelemetryReading objects."""

        reading = TelemetryReading(
            device_id=f"DEV-{row['UDI']}",
            air_temp=float(row['Air temperature [K]']),
            process_temp=float(row['Process temperature [K]']),
            rotational_speed=float(row['Rotational speed [rpm]']),
            torque=float(row['Torque [Nm]']),
            tool_wear=float(row['Tool wear [min]']),
            machine_failure=int(row['Machine failure'])
        )

        # Check whether a reading is valid
        if not reading.is_valid():
            raise InvalidTelemetryError("Invalid telemetry reading")

        return reading

    def load_data(self):
        """Method that loads data from csv file"""

        self.telemetry_readings = []

        with open(self.csv_file_path, "r", newline="", encoding="utf-8-sig") as file:
            csv_reader = csv.DictReader(file)

            for row in csv_reader:
                try:
                    reading = self.convert_row_to_telemetry(row)
                    self.telemetry_readings.append(reading)



                except (KeyError, ValueError, TypeError, InvalidTelemetryError) as e:

                    print("Skipping invalid row:", e)


        return self.telemetry_readings

    def get_reading_count(self):
        """Method that returns the number of telemetry readings"""

        return len(self.telemetry_readings)