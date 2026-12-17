"""
This a telemetry class model that has information
from machine sensors
It represents one machine reading at a time
"""


class TelemetryReading:
    """Represents sensor readings from a machine"""
    def __init__(
            self,
            device_id,
            air_temp,
            process_temp,
            rotational_speed,
            torque,
            tool_wear,
            machine_failure,
    ):
        self.device_id = device_id
        self.air_temp = air_temp
        self.process_temp = process_temp
        self.rotational_speed = rotational_speed
        self.torque = torque
        self.tool_wear = tool_wear
        self.machine_failure = machine_failure

    def is_valid(self):
        """Method that checks if the sensor reading is valid"""

        if self.air_temp <= 0:
            return False

        if self.process_temp <= 0:
            return False

        if self.rotational_speed <= 0:
            return False

        if self.torque <= 0:
            return False

        if self.tool_wear < 0:
            return False

        return True

    def get_temperature_difference(self):
        """Method that calculates the difference in temps"""

        return self.process_temp - self.air_temp

    def get_feature_vector(self):
        """Method that returns measurements as a list"""

        return [
            self.air_temp,
            self.process_temp,
            self.rotational_speed,
            self.torque,
            self.tool_wear,
        ]

    def check_failure(self):
        """Method that checks if a machine failure occurs"""

        return self.machine_failure == 1

    def get_results(self):
        """Method that returns telemetry data"""

        print("Device ID:", self.device_id)
        print("Air Temp:", self.air_temp)
        print("Process Temp:", self.process_temp)
        print("Rotational Speed:", self.rotational_speed)
        print("Torque:", self.torque)
        print("Tool Wear:", self.tool_wear)
        print("Machine Failure:", self.machine_failure)