
import frappe
from frappe.utils import nowdate, date_diff

def auto_escalate_overdue_work_orders():
    print("<<<<<<<<<<<<<,testing")
    # Find active overdue Work Orders
    today = nowdate()
    overdue_wos = frappe.get_all(
        "Maintenance Work Order",
        filters={
            "due_date": ["<", today],
            "status": ["not in", ["Completed", "Verified", "Closed"]]
        },
        fields=["name", "due_date", "assigned_to", "department", "property", "building", "room"]
    )

    for wo in overdue_wos:
        days_overdue = date_diff(today, wo.due_date)
        
        # Determine rules based on window
        if 1 <= days_overdue <= 2:
            severity, notify = "Low", "Assigned User"
        elif 3 <= days_overdue <= 5:
            severity, notify = "Medium", "Department Head"
        elif days_overdue >= 6:
            severity, notify = "High", "GM"
            
            # Auto-create Negative Review
            create_auto_negative_review(wo)
        else:
            continue

        # Create Overdue Alert Entry
        alert = frappe.get_doc({
            "doctype": "Overdue Alert",
            "work_order": wo.name,
            "overdue_days": days_overdue,
            "severity": severity,
            "review_date": today
        })
        alert.append("notified_roles", {"role": notify}) # Assumes child table field name
        alert.insert(ignore_permissions=True)

def create_auto_negative_review(wo):
    # Avoid creating duplicate auto-reviews for the same work order
    if frappe.db.exists("Negative Review", {"issue": wo.name, "remarks": "Automated Review: Work Order Overdue 6+ Days"}):
        return

    gm = frappe.db.get_value("Property", wo.property, "gm")
    
    review = frappe.get_doc({
        "doctype": "Negative Review",
        "property": wo.property,
        "gm": gm,
        "severity": "Major",
        "review_date": nowdate(),
        "remarks": "Automated Review: Work Order Overdue 6+ Days"
    })
    review.insert(ignore_permissions=True)