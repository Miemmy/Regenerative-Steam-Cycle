# 🏭 Regenerative Rankine Cycle Analyzer (Assignment 5)

A full-stack engineering tool that digitizes thermodynamic cycle analysis. This project calculates the efficiency and Specific Steam Consumption (SSC) of a Regenerative Rankine Cycle with three closed feedwater heaters.

Built with a **Microservices Architecture** using **FastAPI** for the calculation engine and **Streamlit** for the frontend visualization.

## 🚀 Key Features
* **Scientific Computation:** Uses `CoolProp` for high-precision thermodynamic property lookups (IAPWS-95 standard).
* **Dynamic Optimization:** Automatically calculates optimal bleed pressures based on the "Equal Temperature Rise" rule.
* **Interactive UI:** Real-time adjustment of boiler pressure, superheat temperature, and condenser pressure.
* **Visualization:** Generates dynamic T-s (Temperature-Entropy) diagrams with saturation domes.

## 🛠️ Architecture
The project is split into two distinct services demonstrating separation of concerns:

1.  **Backend (`api.py`):** A **FastAPI** server that acts as the physics engine. It accepts JSON payloads, runs the thermodynamic solver (`solver.py`), and returns calculated metrics.
2.  **Frontend (`app.py`):** A **Streamlit** dashboard that handles user input and visualizes the data fetched from the API.

## 📦 Installation

### Prerequisites
* Python 3.8+

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd thermo_project

Terminal 1: Start the API Server

Bash

uvicorn api:app --reload

Terminal 2: Launch the Dashboard

Bash

streamlit run app.py