"""
This class represents a reallife class manager
He handles machine failures
"""



class AlertManager:
    """Manges machine failures and alerts"""

    def __init__(self):
        self.alerts = []

    def generate_alert(self, prediction):
        """Generates alerts from a failed prediction"""

        if prediction["risk_level"] == "HIGH":
             alert_status = "CRITICAL"

        elif prediction["risk_level"] == "MEDIUM":
             alert_status = "WARNING"

        else:
             return None

        alert = {
            "device_id": prediction["device_id"],
            "risk_score": prediction["risk_score"],
            "risk_level": prediction["risk_level"],
            "alert_status": alert_status,
            "reasons": prediction["reasons"],
        }

        return alert

    def generate_alerts(self, predictions):
        """Generates alerts for multiple prediction"""

        self.alerts = []

        for prediction in predictions:
            alert = self.generate_alert(prediction)

            if alert is not None:
                self.alerts.append(alert)

        return self.alerts

    def display_alerts(self):
        """Displays alerts"""

        for alert in self.alerts:
            print("----------------------")
            print("Device id: ", alert["device_id"])
            print("Risk level: ", alert["risk_level"])
            print("Alert status: ", alert["alert_status"])
            print("Risk score: ", alert["risk_score"])
            print("Reasons:", ",".join(alert["reasons"]))


    def save_alerts(self,file_path):
        """Saves alerts to a txt file"""

        with open(file_path, "w", encoding="utf-8") as file:
            for alert in self.alerts:
                file.write("-----------------------\n")
                file.write(f"Device ID: {alert['device_id']}\n")
                file.write(f"Risk level: {alert['risk_level']}\n")
                file.write(f"Alert status: {alert['alert_status']}\n")
                file.write(f"Risk score: {alert['risk_score']}\n")
                file.write(f"Reasons: {','.join(alert['reasons'])}\n")


    def get_alert_count(self):
        """Returns the number of alerts"""
        return len(self.alerts)
