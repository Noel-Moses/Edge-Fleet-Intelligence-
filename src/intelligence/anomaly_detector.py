"""
This class Detects anomalies in machines and
Telemetry readings

"""


class AnomalyDetector:
    """Detection of Anomalies"""

    def __init__(self):
        """Initialize variables"""
        self.anomalies = []

        #Detection waypoint Threshold
        self.max_temperature_difference = 19
        self.min_rotational_speed = 1200
        self.max_rotational_speed = 2900
        self.max_torque = 60
        self.max_tool_wear = 292

    def check_reading(self, reading):
        """ Checks a telemetry reading for anomalies """

        reasons = []

        if reading.get_temperature_difference() > self.max_temperature_difference:
            reasons.append("High temperature difference")

        if reading.rotational_speed < self.min_rotational_speed:
            reasons.append("Moderate speed too low")

        if reading.rotational_speed > self.max_rotational_speed:
            reasons.append("Moderate speed too high")

        if reading.torque > self.max_torque:
            reasons.append("High torque")

        if reading.tool_wear > self.max_tool_wear:
            reasons.append("Extreme tool wear")

        return reasons

    def detect_anomalies(self, readings):
        """Checks all telemetry readings for anomalies"""

        self.anomalies = []

        for reading in readings:
            reasons = self.check_reading(reading)

            if reasons:
                anomaly = {
                    "device_id": reading.device_id,
                    "reasons": reasons,
                }

                self.anomalies.append(anomaly)

        return self.anomalies

    def get_anomalies(self):
        """Returns all detected anomalies"""

        return self.anomalies

    def get_anomaly_count(self):
        """Gets total of detected anomalies"""

        return len(self.anomalies)

    def clear_anomalies(self):
        """Removes previously detected anomalies"""

        self.anomalies = []

