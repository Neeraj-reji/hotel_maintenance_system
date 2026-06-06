# Copyright (c) 2026, Neeraj R and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime


class MaintenanceWorkOrder(Document):
    def validate(self):
        # 2.3 Work Order Validation on Completion
        if self.status == "Completed":
            if not self.completion_remarks:
                frappe.throw("Completion Remarks are mandatory to mark this Work Order as Completed.")
            if not self.completion_photo:
                frappe.throw("Completion Photo is mandatory to mark this Work Order as Completed.")
            
            if not self.completion_date:
                self.completion_date = now_datetime()
