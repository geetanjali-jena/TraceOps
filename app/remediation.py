
def execute_remediation(approved, resolution):

    if not approved:
        print("\nRemediation cancelled.")
        return "ERROR"

    print("\n========== REMEDIATION ==========")
    print("Executing simulated fix...")
    print("Action:", resolution["recommended_action"])

    service_status = "HEALTHY"

    print("Simulated fix completed!")
    return service_status
