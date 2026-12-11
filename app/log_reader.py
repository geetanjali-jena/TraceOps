import json

with open("logs/application.log", "r") as file:
    for line in file:
        incident = json.loads(line)
        print("Service:", incident["service"])
        print("Status:", incident["status"])
        print("Error:", incident["error"])
        print("HTTP Code:", incident["http_code"])
        print("--------------------------")