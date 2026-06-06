app_name = "hotel_maintenance"
app_title = "Hotel Maintenance"
app_publisher = "Neeraj R"
app_description = "For managing hotel maintenance"
app_email = "neeraj@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "hotel_maintenance",
# 		"logo": "/assets/hotel_maintenance/logo.png",
# 		"title": "Hotel Maintenance",
# 		"route": "/hotel_maintenance",
# 		"has_permission": "hotel_maintenance.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/hotel_maintenance/css/hotel_maintenance.css"
# app_include_js = "/assets/hotel_maintenance/js/hotel_maintenance.js"
# app_include_js = "/assets/hotel_maintenance/js/custom_login_injector.js"

# include js, css files in header of web template
# web_include_css = "/assets/hotel_maintenance/css/hotel_maintenance.css"
# web_include_js = "/assets/hotel_maintenance/js/hotel_maintenance.js"
web_include_js = "/assets/hotel_maintenance/js/custom_login_injector.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "hotel_maintenance/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "hotel_maintenance/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "hotel_maintenance.utils.jinja_methods",
# 	"filters": "hotel_maintenance.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "hotel_maintenance.install.before_install"
# after_install = "hotel_maintenance.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "hotel_maintenance.uninstall.before_uninstall"
# after_uninstall = "hotel_maintenance.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "hotel_maintenance.utils.before_app_install"
# after_app_install = "hotel_maintenance.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "hotel_maintenance.utils.before_app_uninstall"
# after_app_uninstall = "hotel_maintenance.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "hotel_maintenance.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }
doc_events = {
    "Maintenance Work Order": {
        "on_update": "hotel_maintenance.hotel_maintenance.issue_resolution.calculate_issue_resolution_time"
    }
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"hotel_maintenance.tasks.all"
# 	],
# 	"daily": [
# 		"hotel_maintenance.tasks.daily"
# 	],
# 	"hourly": [
# 		"hotel_maintenance.tasks.hourly"
# 	],
# 	"weekly": [
# 		"hotel_maintenance.tasks.weekly"
# 	],
# 	"monthly": [
# 		"hotel_maintenance.tasks.monthly"
# 	],
# }
scheduler_events = {
    "daily": [
        "hotel_maintenance.hotel_maintenance.cron_job.auto_escalate_overdue_work_orders"
    ]
}

# Testing
# -------

# before_tests = "hotel_maintenance.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "hotel_maintenance.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "hotel_maintenance.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["hotel_maintenance.utils.before_request"]
# after_request = ["hotel_maintenance.utils.after_request"]

# Job Events
# ----------
# before_job = ["hotel_maintenance.utils.before_job"]
# after_job = ["hotel_maintenance.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"hotel_maintenance.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

fixtures = [
    {
        "dt": "Role",
        "filters": [
            ["name", "in", ["Hotel GM", "Senior General Manager", "Director", "Maintenance Employee", "Inspection Team"]]
        ]
    },
    {
        "dt": "Custom DocPerm",
        "filters": [
            ["role", "in", ["Hotel GM", "Senior General Manager", "Director", "Maintenance Employee"]]
        ]
    }
    # {
    #     "dt": "Workspace",
    #     "filters": [
    #         ["title", "in", ["Home", "Public"]]
    #     ]
    # }
]