
"""Main application for Edge AI Fleet Intelligence."""

from collections import Counter

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.prompt import Prompt
from rich.text import Text

from src.data import DataHandler
from src.intelligence import AnomalyDetector, FailurePredictor
from src.alerts import AlertManager


console = Console()

# Application data
app_data = {
    "readings": [],
    "anomalies": [],
    "predictions": [],
    "alerts": [],
    "actual_failures": 0,
    "analysed": False
}


def show_header():
    """Display the application heading."""

    console.print(
        Panel(
            Text(
                "EDGE AI FLEET INTELLIGENCE",
                justify="center",
                style="bold cyan"
            ),
            subtitle="PREDICTIVE MAINTENANCE MONITORING SYSTEM",
            border_style="cyan"
        )
    )


def show_dashboard():
    """Display the system dashboard."""

    console.print("\n[bold cyan]SYSTEM OVERVIEW[/bold cyan]\n")

    if not app_data["analysed"]:
        console.print(
            Panel(
                "Analysis has not been performed yet.\n"
                "Select Run Analysis to load machine telemetry.",
                title="SYSTEM STATUS",
                border_style="yellow"
            )
        )
        return

    readings = app_data["readings"]
    predictions = app_data["predictions"]

    risk_counts = Counter(
        prediction["risk_level"] for prediction in predictions
    )

    metrics = [
        Panel(
            f"[bold cyan]{len(readings):,}[/bold cyan]",
            title="Telemetry Records",
            border_style="cyan"
        ),
        Panel(
            f"[bold red]{app_data['actual_failures']:,}[/bold red]",
            title="Actual Failures",
            border_style="red"
        ),
        Panel(
            f"[bold yellow]{len(app_data['anomalies']):,}[/bold yellow]",
            title="Anomalies",
            border_style="yellow"
        ),
        Panel(
            f"[bold green]{len(app_data['alerts']):,}[/bold green]",
            title="Alerts",
            border_style="green"
        )
    ]

    console.print(Columns(metrics, equal=True, expand=True))

    risk_table = Table(
        title="FAILURE RISK DISTRIBUTION",
        show_lines=True
    )

    risk_table.add_column("Risk Level")
    risk_table.add_column("Predictions", justify="right")

    for level in ["HIGH", "MEDIUM", "LOW"]:
        risk_table.add_row(
            level,
            str(risk_counts.get(level, 0))
        )

    console.print(risk_table)


def run_analysis():
    """Load data and execute the analysis modules."""

    console.print("\n[bold cyan]RUNNING MACHINE ANALYSIS[/bold cyan]")

    try:
        with console.status("[bold green]Loading telemetry data..."):
            handler = DataHandler("data/raw/ai4i2020.csv")
            readings = handler.load_data()

        if not readings:
            console.print("[red]No valid readings found.[/red]")
            return

        with console.status("[bold green]Detecting anomalies..."):
            detector = AnomalyDetector()
            anomalies = detector.detect_anomalies(readings)

        with console.status("[bold green]Predicting failure risks..."):
            predictor = FailurePredictor()
            predictions = predictor.predict_failures(readings)

        with console.status("[bold green]Generating alerts..."):
            manager = AlertManager()
            alerts = manager.generate_alerts(predictions)

        actual_failures = sum(
            1 for reading in readings if reading.check_failure()
        )

        manager.save_alerts("data/processed/alerts.txt")

        # Store results for the other dashboard sections
        app_data["readings"] = readings
        app_data["anomalies"] = anomalies
        app_data["predictions"] = predictions
        app_data["alerts"] = alerts
        app_data["actual_failures"] = actual_failures
        app_data["analysed"] = True

        console.print(
            Panel(
                "[bold green]Analysis completed successfully![/bold green]\n\n"
                f"Telemetry records: {len(readings):,}\n"
                f"Actual failures: {actual_failures:,}\n"
                f"Anomalies detected: {len(anomalies):,}\n"
                f"Predictions generated: {len(predictions):,}\n"
                f"Alerts generated: {len(alerts):,}",
                title="ANALYSIS REPORT",
                border_style="green"
            )
        )

    except FileNotFoundError:
        console.print(
            "[bold red]Dataset not found. Check the CSV file path.[/bold red]"
        )


def show_telemetry():
    """Browse machine telemetry readings."""

    if not app_data["analysed"]:
        console.print("[yellow]Run analysis first.[/yellow]")
        return

    search = Prompt.ask(
        "Enter Device ID to search, or press Enter for all",
        default=""
    ).strip().upper()

    readings = app_data["readings"]

    if search:
        readings = [
            reading for reading in readings
            if search in reading.device_id.upper()
        ]

    table = Table(
        title="MACHINE TELEMETRY EXPLORER",
        show_lines=True
    )

    table.add_column("Device ID")
    table.add_column("Air Temp")
    table.add_column("Process Temp")
    table.add_column("Speed")
    table.add_column("Torque")
    table.add_column("Tool Wear")
    table.add_column("Actual Failure")

    for reading in readings[:15]:
        table.add_row(
            reading.device_id,
            str(reading.air_temp),
            str(reading.process_temp),
            str(reading.rotational_speed),
            str(reading.torque),
            str(reading.tool_wear),
            "YES" if reading.check_failure() else "NO"
        )

    console.print(table)
    console.print(
        f"Showing {min(len(readings), 15)} of {len(readings)} matching records."
    )


def show_anomalies():
    """Display detected anomalies."""

    if not app_data["analysed"]:
        console.print("[yellow]Run analysis first.[/yellow]")
        return

    table = Table(title="ANOMALY MONITOR", show_lines=True)

    table.add_column("Device ID")
    table.add_column("Detection Reasons")

    for anomaly in app_data["anomalies"][:20]:
        table.add_row(
            anomaly["device_id"],
            ", ".join(anomaly["reasons"])
        )

    console.print(table)
    console.print(
        f"Total detected anomalies: {len(app_data['anomalies']):,}"
    )


def show_predictions():
    """Display failure prediction statistics."""

    if not app_data["analysed"]:
        console.print("[yellow]Run analysis first.[/yellow]")
        return

    table = Table(title="FAILURE RISK ANALYSIS", show_lines=True)

    table.add_column("Device ID")
    table.add_column("Risk Score", justify="right")
    table.add_column("Risk Level")
    table.add_column("Reasons")

    for prediction in app_data["predictions"][:20]:
        table.add_row(
            prediction["device_id"],
            str(prediction["risk_score"]),
            prediction["risk_level"],
            ", ".join(prediction["reasons"]) or "No risk conditions"
        )

    console.print(table)
    console.print(
        f"Total predictions: {len(app_data['predictions']):,}"
    )


def show_alerts():
    """Display generated machine alerts."""

    if not app_data["analysed"]:
        console.print("[yellow]Run analysis first.[/yellow]")
        return

    table = Table(title="ALERT MANAGEMENT CENTRE", show_lines=True)

    table.add_column("Device ID")
    table.add_column("Alert Status")
    table.add_column("Risk Level")
    table.add_column("Risk Score")
    table.add_column("Reasons")

    for alert in app_data["alerts"]:
        table.add_row(
            alert["device_id"],
            alert["alert_status"],
            alert["risk_level"],
            str(alert["risk_score"]),
            ", ".join(alert["reasons"])
        )

    console.print(table)
    console.print(f"Total alerts: {len(app_data['alerts']):,}")


def main():
    """Run the interactive terminal application."""

    while True:
        console.clear()
        show_header()
        show_dashboard()

        menu = Table(title="MAIN MENU", show_header=False)
        menu.add_column("Option", style="bold cyan")
        menu.add_column("Function")

        menu.add_row("1", "Run Machine Analysis")
        menu.add_row("2", "Telemetry Data Explorer")
        menu.add_row("3", "Anomaly Monitoring")
        menu.add_row("4", "Failure Risk Analysis")
        menu.add_row("5", "Alert Management Centre")
        menu.add_row("6", "Exit Application")

        console.print(menu)

        choice = Prompt.ask(
            "\nSelect an option",
            choices=["1", "2", "3", "4", "5", "6"]
        )

        console.clear()
        show_header()

        if choice == "1":
            run_analysis()

        elif choice == "2":
            show_telemetry()

        elif choice == "3":
            show_anomalies()

        elif choice == "4":
            show_predictions()

        elif choice == "5":
            show_alerts()

        elif choice == "6":
            console.print(
                Panel(
                    "[bold green]Thank you for using Edge AI Fleet Intelligence.[/bold green]",
                    border_style="green"
                )
            )
            break

        Prompt.ask("\nPress Enter to return to the dashboard", default="")


if __name__ == "__main__":
    main()
