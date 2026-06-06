# Copyright (c) 2026, Neeraj R and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MaintenanceIssue(Document):
    def validate(self):
        # 2.4 Issue Closure Constraint
        if self.status in ["Verified", "Closed"]:
            pending_wos = frappe.get_all(
                "Maintenance Work Order",
                filters={
                    "issue": self.name,
                    "status": ["not in", ["Completed", "Verified"]]
                }
            )
            if pending_wos:
                frappe.throw("Cannot close/verify this issue because linked Work Orders are not yet Completed or Verified.")
