// Copyright (c) 2026, Neeraj R and contributors
// For license information, please see license.txt

frappe.query_reports["Overdue Work Order Summary"] = {
    "filters": [
        {
            "fieldname": "property",
            "label": __("Property"),
            "fieldtype": "Link",
            "options": "Property"
        }
    ]
};