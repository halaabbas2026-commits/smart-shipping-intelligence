"""Smart Shipping Intelligence System
A beginner-friendly, rule-based analytics and decision-support project.
All shipment and complaint records below are fictional sample data.
"""
from datetime import date, timedelta

TODAY = date.today()

# 1) Sample shipping data
shipments = [
    {"id": "SH101", "city": "Amman", "status": "Delivered", "fee": 5,
     "promised": TODAY - timedelta(days=5), "delivered": TODAY - timedelta(days=6)},
    {"id": "SH102", "city": "Irbid", "status": "In Transit", "fee": 4,
     "promised": TODAY - timedelta(days=3), "delivered": None},
    {"id": "SH103", "city": "Zarqa", "status": "In Transit", "fee": 3,
     "promised": TODAY + timedelta(days=1), "delivered": None},
    {"id": "SH104", "city": "Aqaba", "status": "Delivered", "fee": 7,
     "promised": TODAY - timedelta(days=4), "delivered": TODAY - timedelta(days=2)},
    {"id": "SH105", "city": "Irbid", "status": "Pending", "fee": 4,
     "promised": TODAY - timedelta(days=2), "delivered": None},
    {"id": "SH106", "city": "Amman", "status": "Delivered", "fee": 5,
     "promised": TODAY - timedelta(days=3), "delivered": TODAY - timedelta(days=3)},
]

# 2) Customer complaints
complaints = [
    {"id": "C01", "shipment_id": "SH102", "type": "Late Delivery",
     "days_open": 3, "resolved": False},
    {"id": "C02", "shipment_id": "SH104", "type": "Damaged Package",
     "days_open": 2, "resolved": False},
    {"id": "C03", "shipment_id": "SH105", "type": "Lost Package",
     "days_open": 6, "resolved": False},
    {"id": "C04", "shipment_id": "SH101", "type": "Wrong Address",
     "days_open": 1, "resolved": True},
]

# 3) Core calculations
def days_late(shipment):
    """Delay relative to promised delivery date, in whole calendar days."""
    actual_date = shipment["delivered"] or TODAY
    return max(0, (actual_date - shipment["promised"]).days)


def priority_score(complaint, shipment):
    """Transparent business rules, not machine learning."""
    weights = {"Lost Package": 55, "Damaged Package": 35,
               "Late Delivery": 20, "Wrong Address": 10}
    score = (weights.get(complaint["type"], 10)
             + min(days_late(shipment) * 8, 32)
             + min(complaint["days_open"] * 3, 18))
    return min(score, 100)


def priority_label(score):
    if score >= 70:
        return "CRITICAL"
    if score >= 40:
        return "HIGH"
    return "NORMAL"


def track_shipment(tracking_id):
    for shipment in shipments:
        if shipment["id"] == tracking_id:
            return shipment
    return None


def print_shipping_report():
    total = len(shipments)
    delivered = [s for s in shipments if s["status"] == "Delivered"]
    active = [s for s in shipments if s["status"] != "Delivered"]
    on_time = sum(days_late(s) == 0 for s in delivered)
    overdue = [s for s in active if days_late(s) > 0]
    open_complaints = [c for c in complaints if not c["resolved"]]

    on_time_rate = (100 * on_time / len(delivered)) if delivered else 0
    overdue_rate = (100 * len(overdue) / len(active)) if active else 0
    complaint_rate = (100 * len({c["shipment_id"] for c in complaints}) / total) if total else 0
    fees = sum(s["fee"] for s in shipments)

    print("=" * 60)
    print("          SMART SHIPPING INTELLIGENCE SYSTEM")
    print("          Report date:", TODAY)
    print("=" * 60)
    print("\n1. SHIPMENT TRACKING")
    for s in shipments:
        print(f'{s["id"]:6} | {s["city"]:6} | {s["status"]:10} | '
              f'{days_late(s)} day(s) late')

    print("\n2. OPERATIONS KPIs")
    print("Total shipments:", total)
    print("Delivered shipments:", len(delivered))
    print("Active overdue shipments:", len(overdue))
    print(f"On-time delivery rate (delivered only): {on_time_rate:.1f}%")
    print(f"Active overdue rate (undelivered only): {overdue_rate:.1f}%")
    print(f"Shipments with a recorded complaint: {complaint_rate:.1f}%")
    print("Unresolved complaints:", len(open_complaints))
    print("Total listed shipping fees:", fees, "JOD")

    print("\n3. COMPLAINT PRIORITY RANKING")
    ranked = []
    for c in open_complaints:
        related_shipment = track_shipment(c["shipment_id"])
        if related_shipment:
            score = priority_score(c, related_shipment)
            ranked.append((score, c))
    ranked.sort(reverse=True, key=lambda item: item[0])
    for score, complaint in ranked:
        print(f'{complaint["id"]} | {complaint["type"]:15} | '
              f'{complaint["shipment_id"]} | {score}/100 ({priority_label(score)})')

    print("\n4. MANAGEMENT RECOMMENDATIONS")
    if overdue:
        for s in overdue:
            print(f'- Contact dispatch about {s["id"]} ({s["city"]}): '
                  f'{days_late(s)} day(s) overdue.')
    if ranked and ranked[0][0] >= 70:
        print("- Escalate critical unresolved complaints to a supervisor.")
    if delivered and on_time_rate < 80:
        print("- Review delivery planning: on-time rate is below 80% target.")
    if not overdue and not ranked and on_time_rate >= 80:
        print("- No urgent issue detected in the sample data.")

    print("\n5. TRACK A SAMPLE SHIPMENT")
    tracking_id = "SH105"  # Change this ID to test tracking.
    result = track_shipment(tracking_id)
    if result:
        print(f'{tracking_id}: {result["city"]} | {result["status"]} | '
              f'{days_late(result)} day(s) late')
    else:
        print("Shipment not found")
    print("\nNote: This demo uses fictional data and rule-based scoring.")


if __name__ == "__main__":
    print_shipping_report()
