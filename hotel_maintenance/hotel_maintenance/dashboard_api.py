import frappe
from frappe.utils import nowdate, add_days, time_diff_in_hours

@frappe.whitelist()
def get_director_dashboard_data():
    today = nowdate()
    seven_days_ago = add_days(today, -7)
    thirty_days_ago = add_days(today, -30)

    # 1. KPI Calculations [cite: 22]
    open_issues_today = frappe.db.count("Maintenance Issue", {"raised_date": [">=", today], "status": "Open"})
    overdue_wos = frappe.db.count("Maintenance Work Order", {"status": "Overdue"})
    neg_reviews_7d = frappe.db.count("Negative Review", {"review_date": [">=", seven_days_ago]})
    
    # Avg Resolution Time
    resolved_issues = frappe.get_all("Maintenance Issue", filters={"status": ["in", ["Closed", "Verified"]]}, fields=["resolution_hours"])
    hours = [i.resolution_hours for i in resolved_issues if i.resolution_hours]
    avg_res_time = round(sum(hours) / len(hours), 1) if hours else 0

    # 2. Property Health Table [cite: 23]
    properties = frappe.get_all("Property", fields=["name", "gm"])
    health_table = []

    for p in properties:
        open_issues = frappe.db.count("Maintenance Issue", {"property": p.name, "status": "Open"})
        completed_30d = frappe.db.count("Maintenance Issue", {
            "property": p.name, 
            "status": ["in", ["Closed", "Verified"]],
            "modified": [">=", thirty_days_ago]
        })
        
        neg_reviews_30d = frappe.get_all("Negative Review", filters={
            "property": p.name,
            "review_date": [">=", thirty_days_ago]
        }, fields=["points"])
        neg_points = sum([r.points for r in neg_reviews_30d])
        
        # Health score calculation rule: (100 - points*2, min 0) [cite: 23]
        health_score = max(100 - (neg_points * 2), 0)

        health_table.append({
            "property": p.name,
            "gm": p.gm,
            "open_issues": open_issues,
            "completed_issues": completed_30d,
            "negative_points": neg_points,
            "health_score": health_score
        })

    return {
        "kpis": {
            "open_issues_today": open_issues_today,
            "overdue_wos": overdue_wos,
            "neg_reviews_7d": neg_reviews_7d,
            "avg_res_time": f"{avg_res_time} hrs"
        },
        "health_table": health_table
    }

@frappe.whitelist()
def get_gm_dashboard_data():
    user = frappe.session.user
    # Find property assigned to this GM [cite: 5, 11]
    property_name = frappe.db.get_value("Property", {"gm": user}, "name")
    
    if not property_name:
        return {"error": "No property linked to this GM account."}

    # 1. Open issues under GM's property [cite: 26]
    open_issues = frappe.db.count("Maintenance Issue", {"property": property_name, "status": "Open"})
    
    # 2. Overdue work orders [cite: 27]
    overdue_wos = frappe.db.count("Maintenance Work Order", {"property": property_name, "status": "Overdue"})
    
    # 3. Total negative review points + escalation warnings [cite: 28]
    reviews = frappe.get_all("Negative Review", filters={"property": property_name}, fields=["name", "points"])
    total_points = sum([r.points for r in reviews])
    
    escalations = 0
    for r in reviews:
        escalations += frappe.db.count("Escalation Entry", {"parent": r.name})

    return {
        "property": property_name,
        "open_issues": open_issues,
        "overdue_wos": overdue_wos,
        "total_points": total_points,
        "escalation_warnings": escalations
    }