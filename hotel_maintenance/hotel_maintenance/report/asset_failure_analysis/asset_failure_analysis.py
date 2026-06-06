# Copyright (c) 2026, Neeraj R and contributors
# For license information, please see license.txt

# import frappe


# def execute(filters=None):
# 	columns, data = [], []
# 	return columns, data

import frappe
from frappe.utils import date_diff

def execute(filters=None):
    columns = [
        {"label": "Asset Category", "fieldname": "category", "fieldtype": "Data", "width": 140},
        {"label": "Asset Name", "fieldname": "asset_name", "fieldtype": "Link", "options": "Room Asset", "width": 140},
        {"label": "Total Issues Count", "fieldname": "issues_count", "fieldtype": "Int", "width": 120},
        {"label": "Avg Days Between Failures", "fieldname": "avg_days_between", "fieldtype": "Float", "width": 180},
        {"label": "Common Problem Description", "fieldname": "common_problem", "fieldtype": "Text", "width": 200},
        {"label": "Properties Affected", "fieldname": "properties", "fieldtype": "Data", "width": 150}
    ]

    assets = frappe.get_all("Room Asset", fields=["name", "asset_name", "category", "property"])
    data = []

    for asset in assets:
        issues = frappe.get_all(
            "Maintenance Issue", 
            filters={"asset": asset.name}, 
            fields=["raised_date", "description"], 
            order_by="raised_date asc"
        )
        
        if not issues:
            continue

        # Calculate Mean Time Between Failures (MTBF) day intervals
        days_diff_sum = 0
        if len(issues) > 1:
            for i in range(len(issues) - 1):
                days_diff_sum += date_diff(issues[i+1].raised_date, issues[i].raised_date)
            avg_days = days_diff_sum / (len(issues) - 1)
        else:
            avg_days = 0 

        # Pull descriptions to approximate the common issues reported
        descriptions = [i.description for i in issues if i.description]
        common_desc = max(set(descriptions), key=descriptions.count) if descriptions else "N/A"

        data.append({
            "category": asset.category,
            "asset_name": asset.name,
            "issues_count": len(issues),
            "avg_days_between": avg_days,
            "common_problem": common_desc,
            "properties": asset.property
        })

    return columns, data
