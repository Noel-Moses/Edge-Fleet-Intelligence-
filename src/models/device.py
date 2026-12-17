"""
This is class that represents real life devices
it also defines the basic operations of a device
"""
from zmq.green import device


class Device:
    """Represents a device"""

    VALID_STATUSES = ("ACTIVE", "WARNING", "FAILED", "OFFLINE")

    def __init__(self,device_id, device_type, location):
        self.device_id = device_id
        self.device_type = device_type
        self.location = location
        self.status = "ACTIVE"

    def update_status(self, new_status):
        self.status = new_status

    def get_status(self):
        return self.status

    def get_details(self):
        print("Device ID", self.device_id)
        print("Device Type", self.device_type)
        print("Location", self.location)
        print("Status", self.status)

    def is_active(self):
        if self.status == "ACTIVE":
            return True
        else:
            return False


