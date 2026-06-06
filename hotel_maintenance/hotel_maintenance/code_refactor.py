import frappe
from frappe.utils import nowdate


@frappe.whitelist()
def update_overdue_status():
    today = frappe.utils.nowdate()

    # 1. Update all Overdue Work Orders in a single highly efficient database query
    frappe.db.sql("""
        UPDATE `tabMaintenance Work Order`
        SET status = 'Overdue', modified = NOW()
        WHERE status NOT IN ('Completed', 'Verified', 'Closed')
          AND due_date IS NOT NULL 
          AND due_date < %s
    """, (today,))

    # 2. Identify the issues that now possess overdue work orders
    issues_with_overdue_wos = frappe.get_all(
        "Maintenance Work Order",
        filters={"status": "Overdue"},
        pluck="issue"
    )
    
    # Filter out empty or None links
    valid_issues = [issue for issue in issues_with_overdue_wos if issue]

    if valid_issues:
        # 3. Batch update flag on parents in one step instead of processing loops
        frappe.db.set_value(
            "Maintenance Issue", 
            {"name": ["in", valid_issues], "status": "Open"}, 
            "has_overdue_work_order", 1, 
            update_modified=True
        )
        
    frappe.db.commit()