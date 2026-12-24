Linux Server Health Monitoring API:
A Python-based Linux system monitoring project built using FastAPI and Psutil. This project collects basic system resource information and exposes it through REST API endpoints.

Overview:
The objective of this project is to build a lightweight system monitoring application that retrieves system health information from a Linux machine.

The project monitors:
CPU utilization
Memory utilization
Disk utilization

Technologies Used:
Python 3 - Programming language
FastAPI - REST API framework
Psutil - System resource monitoring
Uvicorn - ASGI server
Ubuntu Linux - Development environment
Git and GitHub - Version control

Project Structure:
server_health/
│
├── api.py
├── system_utils.py
├── show_systemhealth.py
├── real_cpu_usage.py
├── get_data.py
├── requirements.txt
├── README.md
└── .gitignore

Features:
1. System Health Monitoring
Uses the Psutil library to retrieve system resource utilization:
CPU usage percentage
RAM usage percentage
Disk usage percentage

2. REST API:
The REST API is developed using FastAPI. The main API application is defined in api.py.
The api.py file imports the reusable get_system_health() function from system_utils.py to collect system resource information.

File: api.py
Responsible for: Creating the FastAPI application.
Defining API endpoints.
Importing and calling the get_system_health() function from system_utils.py.
Returning system metrics as JSON responses.

File: system_utils.py
Contains the reusable get_system_health() function, which uses Psutil to retrieve:
CPU utilization
Memory utilization
Disk utilization

API Endpoints
Endpoint: /hello
method: GET

Description: Basic API health check.
Endpoint: /metrics
Method: GET
Description: Returns CPU, memory, and disk utilization in JSON format.

Step 1: Clone the Repository
git clone https://github.com/Robinrajan91/server_health.git
cd server_health
Step 2: Create a Virtual Environment
python3 -m venv envo
Step 3: Activate the Virtual Environment
source envo/bin/activate
Step 4: Install Dependencies
pip install fastapi "fastapi[standard]" psutil requests
Step 5: Start the API
uvicorn api:app --reload

Accessing the API
Once the application is running, access the following endpoints:
API Base URL
http://127.0.0.1:8000
Hello Endpoint
http://127.0.0.1:8000/hello
System Metrics
http://127.0.0.1:8000/metrics

Interactive API Documentation
http://127.0.0.1:8000/docs

Example API Response
The /metrics endpoint returns system resource utilization in JSON format.
{
    "cpu": 15.2,
    "memory": 48.6,
    "disk": 62.4
}

Objectives
Through this project, I am exploring:
Python functions and reusable modules
Importing and organizing Python modules
Linux system resource monitoring
Working with the Psutil library
Building REST APIs using FastAPI
Understanding JSON responses
Git and GitHub version control

Running Environment
Currently developed and tested locally on Ubuntu Linux.

GitHub: https://github.com/Robinrajan91
