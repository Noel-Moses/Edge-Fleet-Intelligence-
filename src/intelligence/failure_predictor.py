"""
This class predicts failures of machines
Based on certain defined criteria
"""


class FailurePredictor:
    """Predicts failures of machines using telemetry data"""

    def __init__(self):
        self.predictions = []

        #Initial Thresholds
        self.max_temperature_difference = 19
        self.min_rotational_speed = 1200
        self.max_rotational_speed = 2900
        self.max_torque = 50
        self.max_tool_wear = 292

    def predict_failure(self, reading):
        """This method estimates risk of failure for a single telemetry reading"""

        risk_score = 0
        reasons = []

        if reading.get_temperature_difference() > self.max_temperature_difference:
            risk_score += 1

            reasons.append("High temperature difference")

        if reading.rotational_speed < self.min_rotational_speed:
            risk_score += 1

            reasons.append("Low rotation speed")

        elif reading.rotational_speed > self.max_rotational_speed:
            risk_score += 1

            reasons.append("High rotation speed")

        if reading.torque > self.max_torque:
            risk_score += 1

            reasons.append("High torque")

        if reading.tool_wear > self.max_tool_wear:
            risk_score += 1

            reasons.append("Too much wear")

        if risk_score >= 3:
            risk_level = "HIGH"
        elif risk_score == 2:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        prediction = {
            "device_id": reading.device_id,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "reasons": reasons
        }
        return prediction

    def predict_failures(self, readings):
        """This method predicts failures using multiple readings"""

        self.predictions = []

        for reading in readings:
            prediction = self.predict_failure(reading)
            self.predictions.append(prediction)

        return self.predictions

    def get_predictions(self):
        """Gets the number of predictions"""

        return self.predictions

    def get_prediction_count(self):
        """Returns number of predictions"""
        return len(self.predictions)



    def clear_predictions(self):
        """Clears predictions"""
        self.predictions = []
