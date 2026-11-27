"""SMART SHIPPING INTELLIGENCE SYSTEM — VERSION 2
Beginner-friendly Python shipping, complaints and decision-support system.

Runs with Python 3.8+ (standard library only).
Sample records are fictional. This is rule-based analytics, not machine learning.

In W3Schools, DEMO_MODE=True runs a ready-made interactive-feature showcase.
To use the menu, set DEMO_MODE=False and provide inputs via the editor's Input tab.
"""
from datetime import date, timedelta

# Set to False to choose menu commands. On W3Schools use the Input tab.
DEMO_MODE = True
TODAY = date.today()

shipments = [
    {"id": "SH101", "city": "Amman", "status": "Delivered", "fee": 5.0,
     "promised": TODAY-timedelta(days=5), "delivered": TODAY-timedelta(days=6)},
    {"id": "SH102", "city": "Irbid", "status": "In Transit", "fee": 4.0,
     "promised": TODAY-timedelta(days=3), "delivered": None},
    {"id": "SH103", "city": "Zarqa", "status": "In Transit", "fee": 3.0,
     "promised": TODAY+timedelta(days=1), "delivered": None},
    {"id": "SH104", "city": "Aqaba", "status": "Delivered", "fee": 7.0,
     "promised": TODAY-timedelta(days=4), "delivered": TODAY-timedelta(days=2)},
    {"id": "SH105", "city": "Irbid", "status": "Pending", "fee": 4.0,
     "promised": TODAY-timedelta(days=2), "delivered": None},
    {"id": "SH106", "city": "Amman", "status": "Delivered", "fee": 5.0,
     "promised": TODAY-timedelta(days=3), "delivered": TODAY-timedelta(days=3)},
]

complaints = [
    {"id": "C01", "shipment_id": "SH102", "type": "Late Delivery", "days_open": 3, "resolved": False},
    {"id": "C02", "shipment_id": "SH104", "type": "Damaged Package", "days_open": 2, "resolved": False},
    {"id": "C03", "shipment_id": "SH105", "type": "Lost Package", "days_open": 6, "resolved": False},
    {"id": "C04", "shipment_id": "SH101", "type": "Wrong Address", "days_open": 1, "resolved": True},
]

COMPLAINT_TYPES = ("Late Delivery", "Damaged Package", "Lost Package", "Wrong Address")
STATUSES = ("Pending", "In Transit", "Delivered")


def find_shipment(shipment_id):
    """Return a shipment by its tracking ID, or None."""
    for shipment in shipments:
        if shipment["id"].upper() == shipment_id.strip().upper():
            return shipment
    return None


def days_late(shipment):
    """Days after promised delivery (0 when early/on-time)."""
    actual_day = shipment["delivered"] or TODAY
    return max(0, (actual_day - shipment["promised"]).days)


def priority_score(complaint):
    """Rule-based complaint score (0-100); NOT machine learning."""
    shipment = find_shipment(complaint["shipment_id"])
    weights = {"Lost Package": 55, "Damaged Package": 35,
               "Late Delivery": 20, "Wrong Address": 10}
    base = weights.get(complaint["type"], 10)
    lateness = min(days_late(shipment) * 8, 32) if shipment else 0
    age = min(complaint["days_open"] * 3, 18)
    return min(100, base + lateness + age)


def priority_label(score):
    if score >= 70:
        return "CRITICAL"
    if score >= 40:
        return "HIGH"
    return "NORMAL"


def show_shipments():
    print("\n--- ALL SHIPMENTS ---")
    if not shipments:
        print("No shipments found.")
    for s in shipments:
        print(f'{s["id"]:6} | {s["city"]:10} | {s["status"]:10} | '
              f'{s["fee"]:5.2f} JOD | {days_late(s)} day(s) late')


def track_shipment(shipment_id):
    shipment = find_shipment(shipment_id)
    print("\n--- TRACK SHIPMENT ---")
    if shipment is None:
        print("No shipment found for:", shipment_id)
        return
    print("Tracking ID:", shipment["id"])
    print("Destination:", shipment["city"])
    print("Status:", shipment["status"])
    print("Promised date:", shipment["promised"])
    print("Days late:", days_late(shipment))
    print("Shipping fee:", shipment["fee"], "JOD")


def add_shipment(shipment_id, city, status, fee, promised_day, delivered_day=None):
    """Create a record after validating all fields."""
    shipment_id = shipment_id.strip().upper()
    city = city.strip()
    status = status.strip()
    if not shipment_id or find_shipment(shipment_id):
        raise ValueError("Tracking ID must be new and non-empty.")
    if not city:
        raise ValueError("City cannot be empty.")
    if status not in STATUSES:
        raise ValueError("Invalid status: use Pending, In Transit or Delivered.")
    if fee < 0:
        raise ValueError("Shipping fee cannot be negative.")
    if status == "Delivered" and delivered_day is None:
        raise ValueError("Delivered shipments must have a delivery date.")
    if status != "Delivered" and delivered_day is not None:
        raise ValueError("Undelivered shipments cannot have a delivery date.")
    shipments.append({"id": shipment_id, "city": city, "status": status,
                      "fee": fee, "promised": promised_day, "delivered": delivered_day})
    print("Added shipment:", shipment_id)


def update_status(shipment_id, new_status, delivered_day=None):
    shipment = find_shipment(shipment_id)
    if shipment is None:
        raise ValueError("Shipment not found.")
    if new_status not in STATUSES:
        raise ValueError("Invalid status.")
    if new_status == "Delivered" and delivered_day is None:
        raise ValueError("Delivery date is required for Delivered status.")
    if new_status != "Delivered" and delivered_day is not None:
        raise ValueError("Only Delivered shipments may have a delivery date.")
    shipment["status"] = new_status
    shipment["delivered"] = delivered_day
    print("Updated", shipment_id, "to", new_status)


def register_complaint(shipment_id, complaint_type, days_open):
    shipment = find_shipment(shipment_id)
    if shipment is None:
        raise ValueError("Shipment ID does not exist.")
    if complaint_type not in COMPLAINT_TYPES:
        raise ValueError("Invalid complaint type.")
    if days_open < 0:
        raise ValueError("Days open cannot be negative.")
    new_id = "C" + str(max([int(c["id"][1:]) for c in complaints] or [0]) + 1).zfill(2)
    complaint = {"id": new_id, "shipment_id": shipment["id"],
                 "type": complaint_type, "days_open": days_open, "resolved": False}
    complaints.append(complaint)
    print("Registered complaint:", new_id)
    return complaint


def resolve_complaint(complaint_id):
    for c in complaints:
        if c["id"].upper() == complaint_id.upper():
            c["resolved"] = True
            print("Resolved complaint:", c["id"])
            return
    raise ValueError("Complaint not found.")


def analyze_complaints():
    print("\n--- CUSTOMER COMPLAINT ANALYSIS ---")
    open_items = [c for c in complaints if not c["resolved"]]
    print("Total complaints:", len(complaints))
    print("Unresolved:", len(open_items))
    print("Resolved:", len(complaints)-len(open_items))
    print("\nUnresolved complaints ranked by priority:")
    ranked = sorted(open_items, key=priority_score, reverse=True)
    if not ranked:
        print("No unresolved complaints.")
    for c in ranked:
        score = priority_score(c)
        print(f'  {c["id"]:4} | {c["shipment_id"]:6} | {c["type"]:15} | '
              f'{score:3}/100 | {priority_label(score)}')
    return ranked


def calculate_kpis():
    total = len(shipments)
    delivered = [s for s in shipments if s["status"] == "Delivered"]
    active = [s for s in shipments if s["status"] != "Delivered"]
    overdue = [s for s in active if days_late(s) > 0]
    open_items = [c for c in complaints if not c["resolved"]]
    with_complaints = len({c["shipment_id"] for c in complaints})
    on_time = sum(days_late(s) == 0 for s in delivered)
    return {
        "total_shipments": total,
        "delivered": len(delivered),
        "active_overdue": len(overdue),
        "on_time_delivery_pct": 100 * on_time / len(delivered) if delivered else 0,
        "active_overdue_pct": 100 * len(overdue) / len(active) if active else 0,
        "complaint_rate_pct": 100 * with_complaints / total if total else 0,
        "unresolved_complaints": len(open_items),
        "total_shipping_fees": sum(s["fee"] for s in shipments),
    }


def show_kpis():
    k = calculate_kpis()
    print("\n--- BUSINESS INTELLIGENCE KPIs ---")
    print("Total shipments:", k["total_shipments"])
    print("Delivered:", k["delivered"])
    print("Active overdue:", k["active_overdue"])
    print(f'On-time delivery rate (delivered only): {k["on_time_delivery_pct"]:.1f}%')
    print(f'Active overdue rate (undelivered only): {k["active_overdue_pct"]:.1f}%')
    print(f'Shipments with a recorded complaint: {k["complaint_rate_pct"]:.1f}%')
    print("Unresolved complaints:", k["unresolved_complaints"])
    print(f'Total listed shipping fees: {k["total_shipping_fees"]:.2f} JOD')


def show_recommendations():
    k = calculate_kpis()
    overdue = [s for s in shipments
               if s["status"] != "Delivered" and days_late(s) > 0]
    critical = [c for c in complaints
                if not c["resolved"] and priority_score(c) >= 70]
    print("\n--- MANAGEMENT DECISION SUPPORT ---")
    recommendations = []
    for s in overdue:
        recommendations.append(f'Contact dispatch: {s["id"]} in {s["city"]} '
                               f'is {days_late(s)} day(s) overdue.')
    if critical:
        recommendations.append(f'Escalate {len(critical)} critical complaint(s) to a supervisor.')
    if k["delivered"] and k["on_time_delivery_pct"] < 80:
        recommendations.append("Review routing: on-time delivery is below the 80% target.")
    if not recommendations:
        recommendations.append("No urgent action identified in the sample data.")
    for i, rec in enumerate(recommendations, start=1):
        print(str(i) + ".", rec)


def ask_date(prompt):
    """Read YYYY-MM-DD from the menu input."""
    return date.fromisoformat(input(prompt).strip())


def run_menu():
    """Interactive when Python stdin is available (W3Schools Input tab or Terminal)."""
    while True:
        print("\n=== SMART SHIPPING MANAGEMENT MENU ===")
        print("1. View shipments")
        print("2. Track a shipment")
        print("3. Add a shipment")
        print("4. Update shipment status")
        print("5. Register customer complaint")
        print("6. Analyze complaints")
        print("7. View KPIs")
        print("8. Management recommendations")
        print("9. Resolve a complaint")
        print("0. Exit")
        try:
            choice = input("Enter your choice: ").strip()
            if choice == "0":
                print("Thank you for using Smart Shipping!")
                return
            elif choice == "1":
                show_shipments()
            elif choice == "2":
                track_shipment(input("Tracking ID: "))
            elif choice == "3":
                sid = input("New Tracking ID: ")
                city = input("Destination city: ")
                status = input("Status (Pending/In Transit/Delivered): ").strip()
                fee = float(input("Fee in JOD: "))
                promised = ask_date("Promised delivery date (YYYY-MM-DD): ")
                delivered_day = ask_date("Actual delivery date (YYYY-MM-DD): ") if status == "Delivered" else None
                add_shipment(sid, city, status, fee, promised, delivered_day)
            elif choice == "4":
                sid = input("Tracking ID: ")
                status = input("New status (Pending/In Transit/Delivered): ").strip()
                delivered_day = ask_date("Actual delivery date (YYYY-MM-DD): ") if status == "Delivered" else None
                update_status(sid, status, delivered_day)
            elif choice == "5":
                sid = input("Tracking ID: ")
                print("Types:", ", ".join(COMPLAINT_TYPES))
                kind = input("Complaint type: ").strip()
                days = int(input("Days complaint has been open: "))
                register_complaint(sid, kind, days)
            elif choice == "6":
                analyze_complaints()
            elif choice == "7":
                show_kpis()
            elif choice == "8":
                show_recommendations()
            elif choice == "9":
                resolve_complaint(input("Complaint ID: ").strip())
            else:
                print("Please choose a number from 0 to 9.")
        except EOFError:
            print("\nNo more input supplied. In W3Schools, use the Input tab ")
            print("to provide one answer per line, or set DEMO_MODE = True.")
            return
        except (ValueError, TypeError) as error:
            print("Please check the entered values:", error)


def run_demo():
    """Demonstrate real functions without needing keyboard input."""
    print("=" * 55)
    print("      SMART SHIPPING INTELLIGENCE SYSTEM — V2")
    print("      Sample report date:", TODAY)
    print("=" * 55)
    show_shipments()
    show_kpis()
    analyze_complaints()
    show_recommendations()
    track_shipment("SH105")
    print("\n--- DEMO: ADD A NEW SHIPMENT ---")
    add_shipment("SH107", "Madaba", "Pending", 4.5, TODAY + timedelta(days=2))
    track_shipment("SH107")
    print("\n--- DEMO: REGISTER A NEW COMPLAINT ---")
    register_complaint("SH107", "Wrong Address", 1)
    analyze_complaints()
    print("\n--- UPDATED KPI REPORT ---")
    show_kpis()
    print("\nDemo complete. No real company data was used.")
    print("Switch DEMO_MODE to False to use the menu and W3Schools Input tab.")


if __name__ == "__main__":
    if DEMO_MODE:
        run_demo()
    else:
        run_menu()
