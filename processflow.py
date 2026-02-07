# ProcessFlow v3 - Service Request Approval with CSV export

import csv

VALID_TYPES = {"training", "equipment", "travel"}

def normalize(text: str) -> str:
    return text.strip().lower()

def decide_request(req_type: str, amount: float) -> tuple[str, str]:
    req_type = normalize(req_type)

    if req_type not in VALID_TYPES:
        return "REJECTED", f"Unknown request type: {req_type}"

    if amount < 0:
        return "REJECTED", "Amount cannot be negative"

    if amount <= 200:
        return "APPROVED", "Auto-approved (amount <= 200)"
    elif amount <= 1000:
        return "MANAGER_REVIEW", "Needs manager review (200 < amount <= 1000)"
    else:
        return "REJECTED", "Rejected (amount > 1000)"

def read_amount() -> float | None:
    text = input("Amount (e.g., 150.00): ").strip()
    try:
        return float(text)
    except ValueError:
        print("REJECTED: Amount must be a number")
        return None

def save_to_csv(history: list[dict]):
    if not history:
        print("Nothing to save.")
        return

    with open("requests.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["type", "amount", "status", "reason"]
        )
        writer.writeheader()
        writer.writerows(history)

    print("History saved to requests.csv")

def main():
    print("=== ProcessFlow v3: Service Request Approval ===")
    history = []

    while True:
        print("\nChoose an option:")
        print("1) New request")
        print("2) View history")
        print("3) Save history to CSV")
        print("4) Quit")

        choice = input("Enter 1, 2, 3, or 4: ").strip()

        if choice == "4":
            print("Goodbye!")
            break

        if choice == "2":
            if not history:
                print("No requests yet.")
            else:
                for i, item in enumerate(history, start=1):
                    print(f"{i}) {item['type']} | {item['amount']} | {item['status']} | {item['reason']}")
            continue

        if choice == "3":
            save_to_csv(history)
            continue

        if choice != "1":
            print("Invalid choice.")
            continue

        req_type = input("Request type (training/equipment/travel): ")
        amount = read_amount()
        if amount is None:
            continue

        status, reason = decide_request(req_type, amount)
        print(f"{status}: {reason}")

        history.append({
            "type": normalize(req_type),
            "amount": amount,
            "status": status,
            "reason": reason
        })

if __name__ == "__main__":
    main()
