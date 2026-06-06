# Copyright (c) 2026, Neeraj R and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import add_days, now_datetime


class NegativeReview(Document):
	# pass
    def validate(self):
        # 2.1 Points Calculation
        severity_points = {"Minor": 1, "Major": 3, "Critical": 5}
        self.points = severity_points.get(self.severity, 0)
        
        # Fetch GM from Property automatically if not set
        if self.property and not self.gm:
            self.gm = frappe.db.get_value("Property", self.property, "gm")

    def on_update(self):
        # 2.2 Escalation Trigger
        if not self.gm:
            return

        # Sum points for this GM in the last 30 days
        thirty_days_ago = add_days(frappe.utils.nowdate(), -30)
        total_points = frappe.db.get_value(
            "Negative Review",
            {
                "gm": self.gm,
                "review_date": [">=", thirty_days_ago],
                "docstatus": ["<", 2] # Ignore cancelled reviews
            },
            "SUM(points)"
        ) or 0

        # Define thresholds and notification roles/users
        thresholds = [
            {"limit": 50, "level": "Management Action", "notify": "Management"},
            {"limit": 30, "level": "Director Escalation", "notify": "Director"},
            {"limit": 20, "level": "SGM Review", "notify": "Senior General Manager"},
            {"limit": 10, "level": "Warning", "notify": "Hotel GM"}
        ]

        existing_levels = [d.level for d in self.escalation_entry]
        updated = False

        for t in thresholds:
            if total_points >= t["limit"] and t["level"] not in existing_levels:
                self.append("escalation_entry", {
                    "level": t["level"],
                    "escalated_on": now_datetime(),
                    "threshold_points": t["limit"],
                    "notified_to": t["notify"]
                })
                updated = True
                # Break after hitting highest threshold to match simple flow, 
                # or remove 'break' if you want to back-populate all missing thresholds.
                break 

        if updated:
            self.db_update_all() # Update child tables without re-triggering hooks
            
        # 3.1 Real-time toast notification for new reviews
        frappe.publish_realtime(
            'desktop_notification', 
            dict(message=f"New Negative Review raised for Property: {self.property}", title="Alert"),
            room=f"user:{frappe.session.user}"
        )
