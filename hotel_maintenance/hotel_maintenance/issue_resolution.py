
import frappe
from frappe.utils import time_diff_in_hours, nowdate

def calculate_issue_resolution_time(doc, method=None):
    if doc.status == "Verified" and doc.issue:
        # Fetch Issue Raised Date
        issue_info = frappe.db.get_value("Maintenance Issue", doc.issue, ["raised_date", "priority"], as_dict=True)
        if not issue_info or not issue_info.raised_date:
            return
            
        completion_date = doc.completion_date or doc.modified
        res_hours = time_diff_in_hours(completion_date, issue_info.raised_date)
        
        # Store in Issue field
        frappe.db.set_value("Maintenance Issue", doc.issue, "resolution_hours", res_hours, update_modified=False)

        # Evaluate threshold triggers
        prio = issue_info.priority
        trigger_negative = False
        severity = "Minor"

        if prio == "Critical" and res_hours > 24:
            trigger_negative, severity = True, "Critical"
        elif prio == "High" and res_hours > 48:
            trigger_negative, severity = True, "Major"
        elif prio == "Medium" and res_hours > (5 * 24):
            trigger_negative, severity = True, "Minor"
        elif prio == "Low" and res_hours > (7 * 24):
            trigger_negative, severity = True, "Minor"

        if trigger_negative:
            prop, gm = frappe.db.get_value("Maintenance Work Order", doc.name, ["property", "assigned_to"]) # fallback to property defaults
            nr = frappe.get_doc({
                "doctype": "Negative Review",
                "property": doc.property,
                "severity": severity,
                "review_date": nowdate(),
                "remarks": f"Automated Escalation: Resolution time of {round(res_hours, 2)} hours exceeded standard SLA limit."
            })
            nr.insert(ignore_permissions=True)