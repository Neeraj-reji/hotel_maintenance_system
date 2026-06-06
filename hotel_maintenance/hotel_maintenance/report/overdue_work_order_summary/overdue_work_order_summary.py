# Copyright (c) 2026, Neeraj R and contributors
# For license information, please see license.txt

# import frappe


# def execute(filters=None):
# 	columns, data = [], []
# 	return columns, data

import frappe
from frappe.utils import nowdate, date_diff

def execute(filters=None):
    columns = [
        {"label": "Property", "fieldname": "property", "fieldtype": "Link", "options": "Property", "width": 120},
        {"label": "Department", "fieldname": "department", "fieldtype": "Data", "width": 120},
        {"label": "Assigned To", "fieldname": "assigned_to", "fieldtype": "Link", "options": "User", "width": 130},
        {"label": "WO Number", "fieldname": "wo_number", "fieldtype": "Link", "options": "Maintenance Work Order", "width": 120},
        {"label": "Due Date", "fieldname": "due_date", "fieldtype": "Date", "width": 100},
        {"label": "Overdue Days", "fieldname": "overdue_days", "fieldtype": "Int", "width": 110},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
        {"label": "Days Since Last Update", "fieldname": "days_since_update", "fieldtype": "Int", "width": 150}
    ]

    query_filters = {
        "status": "Overdue",
        "due_date": ["<", nowdate()]
    }
    if filters.get("property"):
        query_filters["property"] = filters.get("property")

    wos = frappe.get_all(
        "Maintenance Work Order", 
        filters=query_filters, 
        fields=["name", "property", "department", "assigned_to", "due_date", "status", "modified"]
    )
    
    data = []
    today = nowdate()

    for wo in wos:
        overdue_days = date_diff(today, wo.due_date)
        days_since_update = date_diff(today, wo.modified)

        data.append({
            "property": wo.property,
            "department": wo.department,
            "assigned_to": wo.assigned_to,
            "wo_number": wo.name,
            "due_date": wo.due_date,
            "overdue_days": overdue_days,
            "status": wo.status,
            "days_since_update": days_since_update
        })

    return columns, data