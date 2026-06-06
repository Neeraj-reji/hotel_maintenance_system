# Copyright (c) 2026, Neeraj R and contributors
# For license information, please see license.txt

# import frappe


# def execute(filters=None):
# 	columns, data = [], []
# 	return columns, data

import frappe

def execute(filters=None):
    columns = [
        {"label": "GM", "fieldname": "gm", "fieldtype": "Link", "options": "User", "width": 120},
        {"label": "Property", "fieldname": "property", "fieldtype": "Link", "options": "Property", "width": 120},
        {"label": "Total Issues", "fieldname": "total_issues", "fieldtype": "Int", "width": 100},
        {"label": "Closed Issues", "fieldname": "closed_issues", "fieldtype": "Int", "width": 100},
        {"label": "Closure Rate (%)", "fieldname": "closure_rate", "fieldtype": "Percent", "width": 120},
        {"label": "Avg Resolution Hours", "fieldname": "avg_res_hours", "fieldtype": "Float", "width": 150},
        {"label": "Negative Points", "fieldname": "negative_points", "fieldtype": "Int", "width": 120},
        {"label": "Escalation Count", "fieldname": "escalation_count", "fieldtype": "Int", "width": 120},
        {"label": "Ranking", "fieldname": "ranking", "fieldtype": "Int", "width": 80}
    ]

    # Raw combined logic calculation to maintain extreme simplicity
    properties = frappe.get_all("Property", fields=["name", "gm"])
    data = []

    for prop in properties:
        # Filter issues by month if selected
        issue_filters = {"property": prop.name}
        if filters.get("month"):
            issue_filters["raised_date"] = ["like", f"%-{filters.get('month')}-%"]

        all_issues = frappe.get_all("Maintenance Issue", filters=issue_filters, fields=["status", "resolution_hours"])
        total = len(all_issues)
        closed = len([i for i in all_issues if i.status in ["Closed", "Verified"]])
        
        closure_rate = (closed / total * 100) if total > 0 else 0
        
        res_hours = [i.resolution_hours for i in all_issues if i.resolution_hours]
        avg_hours = (sum(res_hours) / len(res_hours)) if res_hours else 0

        # Negative Points & Escalations (Last 30 Days/Current Context)
        neg_reviews = frappe.get_all("Negative Review", filters={"property": prop.name}, fields=["name", "points"])
        total_points = sum([r.points for r in neg_reviews])
        
        esc_count = 0
        for r in neg_reviews:
            esc_count += frappe.db.count("Escalation Entry", {"parent": r.name})

        data.append({
            "gm": prop.gm,
            "property": prop.name,
            "total_issues": total,
            "closed_issues": closed,
            "closure_rate": closure_rate,
            "avg_res_hours": avg_hours,
            "negative_points": total_points,
            "escalation_count": esc_count,
            "ranking": 0
        })

    # Sort dynamically by closure rate descending & negative points ascending to assign performance ranking
    data = sorted(data, key=lambda x: (-x["closure_rate"], x["negative_points"]))
    for index, row in enumerate(data):
        row["ranking"] = index + 1

    return columns, data
