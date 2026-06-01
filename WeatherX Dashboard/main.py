import json
import os
from datetime import datetime

import requests

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

API_URL = "https://api.open-meteo.com/v1/forecast"

HISTORY_FILE = "weather_history.json"

CITIES = {
    "tirupati": (13.6288, 79.4192),
    "hyderabad": (17.3850, 78.4867),
    "chennai": (13.0827, 80.2707),
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946),
    "kolkata": (22.5726, 88.3639)
}


# =========================
# HISTORY FUNCTIONS
# =========================

def load_history():

    if not os.path.exists(
            HISTORY_FILE
    ):
        return []

    try:

        with open(
                HISTORY_FILE,
                "r"
        ) as file:

            return json.load(file)

    except:

        return []


def save_history(history):

    with open(
            HISTORY_FILE,
            "w"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


# =========================
# WEATHER FETCH
# =========================

def get_weather():

    city = input(
        "Enter City: "
    ).lower()

    if city not in CITIES:

        console.print(
            "[red]City Not Available[/red]"
        )

        return

    lat, lon = CITIES[city]

    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }

    try:

        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        data = response.json()

        weather = data[
            "current_weather"
        ]

        temperature = weather[
            "temperature"
        ]

        windspeed = weather[
            "windspeed"
        ]

        direction = weather[
            "winddirection"
        ]

        console.print(
            Panel(
                f"""
🌍 City: {city.title()}

🌡 Temperature: {temperature} °C

💨 Wind Speed: {windspeed} km/h

🧭 Wind Direction: {direction}
""",
                title="Weather Report"
            )
        )

        history = load_history()

        history.append(
            {
                "city": city,
                "temperature":
                    temperature,
                "windspeed":
                    windspeed,
                "timestamp":
                    str(datetime.now())
            }
        )

        save_history(history)

    except requests.exceptions.RequestException:

        console.print(
            "[red]Network Error[/red]"
        )


# =========================
# VIEW HISTORY
# =========================

def view_history():

    history = load_history()

    if not history:

        console.print(
            "[yellow]No History Found[/yellow]"
        )

        return

    table = Table(
        title="Weather History"
    )

    table.add_column("City")
    table.add_column("Temperature")
    table.add_column("Wind")
    table.add_column("Timestamp")

    for item in history:

        table.add_row(
            item["city"],
            str(
                item["temperature"]
            ),
            str(
                item["windspeed"]
            ),
            item["timestamp"]
        )

    console.print(table)


# =========================
# SEARCH HISTORY
# =========================

def search_history():

    city = input(
        "Search City: "
    ).lower()

    history = load_history()

    found = False

    for item in history:

        if item["city"] == city:

            console.print(
                item
            )

            found = True

    if not found:

        console.print(
            "[red]No Records Found[/red]"
        )


# =========================
# DASHBOARD
# =========================

def dashboard():

    history = load_history()

    total = len(history)

    console.print(
        Panel(
            f"""
📊 Total Searches : {total}

🌍 Supported Cities : {len(CITIES)}
""",
            title="WeatherX Dashboard"
        )
    )


# =========================
# MAIN MENU
# =========================

while True:

    console.print(
        "\n[bold cyan]WEATHERX DASHBOARD[/bold cyan]"
    )

    print("1. Check Weather")
    print("2. View History")
    print("3. Search History")
    print("4. Dashboard")
    print("5. Exit")

    choice = input(
        "\nEnter Choice: "
    )

    if choice == "1":

        get_weather()

    elif choice == "2":

        view_history()

    elif choice == "3":

        search_history()

    elif choice == "4":

        dashboard()

    elif choice == "5":

        break

    else:

        console.print(
            "[red]Invalid Choice[/red]"
        )