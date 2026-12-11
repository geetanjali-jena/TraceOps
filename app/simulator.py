from datetime import datetime
import json
import random

scenarios = [
    {
        "status": "HEALTHY",
        "error": "No error",
        "http_code": 200,
        "response_time_ms": 120,
        "cpu_usage": 35
    },
    {
        "status": "HEALTHY",
        "error": "No error",
        "http_code": 200,
        "response_time_ms": 180,
        "cpu_usage": 45
    },
    {
        "status": "ERROR",
        "error": "Database connection pool exhausted",
        "http_code": 503,
        "response_time_ms": 2500,
        "cpu_usage": 95
    },
    {
        "status": "HEALTHY",
        "error": "No error",
        "http_code": 200,
        "response_time_ms": 150,
        "cpu_usage": 40
    },
    {
        "status": "ERROR",
        "error": "Service response timeout",
        "http_code": 504,
        "response_time_ms": 4000,
        "cpu_usage": 98
    }
]

def generate_incident():
    incident = random.choice(scenarios)

    incident["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    incident["service"] = "Payment Service"

    with open("logs/application.log", "a") as file:
        file.write(json.dumps(incident) + "\n")

    print("Incident saved successfully!")

generate_incident()