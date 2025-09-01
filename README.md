# Endpoint Drift Detector

## Overview
The Endpoint Drift Detector is a project designed to monitor and detect changes in endpoint configurations within an application. It compares baseline configurations against current configurations to identify any drifts, ensuring compliance and security.

## Problem Statement
In modern applications, endpoint configurations can change due to various reasons such as updates, misconfigurations, or unauthorized changes. These drifts can lead to security vulnerabilities, performance issues, and compliance violations. Detecting these changes promptly is crucial for maintaining the integrity of the application.

## Solution
The Endpoint Drift Detector provides a robust solution by implementing a FastAPI backend that handles configuration data and a Streamlit dashboard for visualization. The drift detection script analyzes the configurations and alerts users to any discrepancies.

## Technology Stack
- **Backend**: FastAPI
- **Dashboard**: Streamlit
- **Drift Detection**: Custom Python scripts
- **Data Models**: Pydantic for data validation
- **Dependencies**: Listed in `requirements.txt`

## Application Demo
1. Start the FastAPI backend by running `python backend/main.py`.
2. Access the API endpoints to upload baseline and current configurations.
3. Run the drift detection script to analyze the configurations.
4. Launch the Streamlit dashboard with `streamlit run dashboard/app.py` to visualize the results.

## Business Value
Maintaining compliance and detecting risky changes in endpoint configurations is vital for organizations. This project helps in:
- Reducing security risks by identifying unauthorized changes.
- Ensuring compliance with regulatory standards.
- Enhancing operational efficiency by automating the drift detection process.

## Getting Started
To get started with the project, clone the repository and install the required dependencies listed in `requirements.txt`. Follow the instructions in the respective sections to set up the backend and dashboard.