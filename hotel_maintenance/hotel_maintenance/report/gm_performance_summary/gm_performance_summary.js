// Copyright (c) 2026, Neeraj R and contributors
// For license information, please see license.txt

frappe.query_reports["GM Performance Summary"] = {
    "filters": [
        {
            "fieldname": "month",
            "label": __("Month"),
            "fieldtype": "Select",
            "options": "01\n02\n03\n04\n05\n06\n07\n08\n09\n10\n11\n12",
            "default": frappe.datetime.str_to_obj(frappe.datetime.get_today()).getMonth() + 1
        }
    ]
};