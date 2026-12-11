import json

with open("logs/application.log", "r") as file:
    for line in file:
        incident = json.loads(line)

        if incident["status"] == "ERROR" or incident["http_code"] >= 500:
            print("🚨 INCIDENT DETECTED!")
            print("Service:", incident["service"])
            print("Problem:", incident["error"])
            print("Severity: HIGH")
            print("----------------------")