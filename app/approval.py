
def request_approval(resolution):

    print("\n========== HUMAN APPROVAL ==========")

    print("Recommended solution:")
    print(resolution["suggested_solution"])

    choice = input("\nDo you approve this action? (yes/no): ")

    if choice.lower() == "yes":
        print("Approval granted!")
        return True

    print("Action rejected. No changes will be made.")
    return False
