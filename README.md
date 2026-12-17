EDGE AI FLEET INTELLIGENCE

A Python-predictive maintenance and machine monitoring

Overview

Edge AI Fleet Intelligence is a predictive maintenance application that is designed to analyse machine telemetry, isolate unusual
operating conditions, asses potential failure risks, and raises alerts.

The system utilizes the AI41 2020 open source Predictive Maintenance dataset to showcase how a sensor can support proactive machine
Maintenance and operational decision-making

KEY FEATURES
*Telemetry Management: Loads and process machine sensor readings
from CSV files

*Data Validation: Validates telemetry readings and handles invalid records
using custom exceptions

*Anomaly Detection: Identifies unusual machine operating conditions using
configurable thresholds.

*Failure Prediction: Assigns machine failure risk scores and classifies risk levels
as named LOW, MEDIUM, OR HIGH.

*Alert Management: Generates alerts for elevated failure risks and saved them to a text file

*Interactive Terminal Interface: Provides access to analysis results, telemetry records, anomalies
, predictions, as well as alerts.

TECHNOLOGIES USED
*Python
*Object-Oriented Programming
*CSV data processing
*Rich (terminal Interface)
*Exception handling
*Git and GitHub


PROJECT STRUCTURE
edge-fleet-intelligence/
├── data/       # Raw and processed datasets
├── docs/       # Project documentation
├── models/     # Machine-related models
├── src/        # Application source code
├── README.md
└── .gitignore


INSTALLATION AND SETUP
1.Clone the repository
git clone https://github.com/Noel-Moses/Intelligent_system.git
cd edge-fleet-intelligence

2.Install the required dependency
python -m pip install rich


3.Ensure the dataset is available
Place the AI4I 2020 dataset at:
data/raw/ai4i2020.csv

4.Run the application
python -m src.main

HOW TO USE

Launch the application  from the project directory. The terminal interface
provides the following named instructions

1.Run Machine Analysis - Loads telemetry data and executes analysis
modules.

2.Telemetry Data Explorer - Display and search machine sensor readings.

3.Anomaly Monitoring - Displays detected unusual operating conditions.

4.Failure Risk Analysis - Presents machine failure risk assessments.

5.Alert Management Centre - Display, generated alerts.

6.Exit Application - Close the system


Generated alerts are saved to:
data/processed/alerts.txt

WHAT THE PROJECT ACHIEVES

The project demonstrated how structured machine telemetry can be processed
and analysed to identify unusual operating conditions and highlight machines
that may need maintenance attention and repair.

It also brings together data handling, OOP, validation, rule-based analysis, exception handling
, as well as automated alert generation in a single application.

NOTES
Failure prediction and anomaly detection currently use inbuilt configurable rule-based
threshold. They just demonstrate mechanisms, and are not trained by machine-learning models
neither are they certified industrial safety systems. The dataset's recorded failure labels represent
actual outcomes and are distinct from the systems predictions

PROJECT: EDGE AI FLEET INTELLIGENCE
CATEGORY: PREDICTIVE MAINTENANCE|AI|PYTHON