# AstroTrack CLI 🚀

AstroTrack is a Python-based Command Line Interface (CLI) tool that fetches, processes, and displays live astronomical data. It connects to the NASA Open API to track Near-Earth Objects (NEOs), highlighting their proximity to Earth and flagging potentially hazardous asteroids in real-time.

## Features

* **Live API Integration:** Safely handles HTTP requests to the NASA REST API.
* **Automated Data Parsing:** Flattens and filters deeply nested, noisy JSON payloads into clean data structures.
* **Defensive Design:** Implements network timeout handling and safe dictionary extraction to prevent crashes on missing data.
* **Rich Terminal UI:** Utilizes the `rich` library to render a clean, color-coded, and highly readable data table directly in the terminal.

## Tech Stack

* **Language:** Python 3.10+
* **Libraries:** `requests` (HTTP client), `rich` (Terminal formatting)
* **API:** NASA Near-Earth Object Web Service (NeoWs)

## Installation

To run this project locally, follow these steps:

1. **Clone the repository:**
   `git clone https://github.com/ziyanda-sithole/astrotrack-cli.git`
   `cd astrotrack-cli`

2. **Create a virtual environment:**
   `python3 -m venv venv`
   `source venv/bin/activate`

3. **Install the dependencies:**
   `pip install -r requirements.txt`

## Usage

Ensure your virtual environment is activated, then run the main script from the root directory:

`python3 main.py`

The terminal will display a table of asteroids approaching Earth between today and tomorrow, sorted by their closest miss distance.