Linux Server Health Monitoring API
=====================================
A Python-based Linux system monitoring project built using FastAPI and Psutil.
This project collects basic system resource information and exposes it through REST API endpoints. It is being developed as a hands-on project to explore Python automation, Linux system administration, and API development.

Project Overview
===================
The objective of this project is to build a lightweight system monitoring application that can retrieve system health information from a Linux machine.
Currently, the project monitors:
- CPU utilization
- Memory utilization
- Disk utilization

Technologies Used
=====================
- Python 3 - Programming language
- FastAPI - REST API framework
- Psutil - System resource monitoring
- Uvicorn - ASGI server
- Linux Ubuntu - Development environment
- Git & GitHub - Version control

1. System Health Monitoring

Uses the Psutil library to retrieve system resource utilization:
- CPU usage percentage
- RAM usage percentage
- Disk usage percentage

2. REST API
Built using FastAPI to expose system information through HTTP endpoint:.

Endpoint: /hello
Method: GET
Description: Basic API health check

Endpoint: /metrics
Method: GET
Description: Returns system resource utilization

3. CPU Monitoring
Includes a separate Python script to monitor CPU utilization against a user-defined threshold and report the CPU health status.

Installation and Setup
=================================
Step 1: Clone the repository
git clone https://github.com/Robinrajan91/server_health.git
cd server_health

Step 2: Create a virtual environment
    python3 -m venv envo

Step 3: Activate the virtual environment
    source envo/bin/activate

Step 4: Install dependencies
    pip install fastapi fastapi[standard] psutil requests
Step 5: Start the API

Accessing the API
====================
Once the application is running, access the following endpoints:

API Base URL:
http://127.0.0.1:8000

Hello Endpoint:
http://127.0.0.1:8000/hello

System Metrics:
http://127.0.0.1:8000/metrics

Interactive API Documentation:
http://127.0.0.1:8000/docs

Example API Response
=========================
The /metrics endpoint returns system resource utilization in JSON format.
