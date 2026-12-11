import json
from app.workflow import traceops_workflow
from app.approval import request_approval
from agents.verification_agent import verify_resolution

with open("logs/application.log", "r") as file:
    line = file.readline()
    incident = json.loads(line)

initial_state = {
    "incident": incident,
    "service_status": incident["status"]
}

result = traceops_workflow.invoke(initial_state)
approval = request_approval(result["resolution"])
from app.remediation import execute_remediation

service_status = execute_remediation(
    approval,
    result["resolution"]
)

verification = verify_resolution(service_status)

print("\nFINAL SERVICE STATUS:", service_status)
print("FINAL VERIFICATION:", verification)
print("\n========== TRACEOPS REPORT ==========")

print("Service:", incident["service"])
print("Priority:", result["priority"])

print("\nINVESTIGATION")
print(result["investigation"])

print("\nROOT CAUSE")
print(result["root_cause"])

print("\nRESOLUTION")
print(result["resolution"])

print("\nVERIFICATION")
print(verification)

print("\n========== WORKFLOW COMPLETE ==========")