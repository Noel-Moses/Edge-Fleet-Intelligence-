"""
This a custom Exception class that inherits from
the inbuilt exception class in python

It is raised when an invalid telemetry reading is
passed
"""

class InvalidTelemetryError(Exception):
    """Raised when an invalid telemetry is passed"""
    pass
