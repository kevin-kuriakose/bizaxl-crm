app_name = "bizaxl_crm"
app_title = "BizAxl CRM"
app_publisher = "BizAxl"
app_description = "CRM & Lead management for BizAxl ERP"
app_email = "dev@bizaxl.com"
app_license = "mit"
app_version = "1.0.0"

required_apps = ["frappe", "bizaxl_erp"]

fixtures = [
    {"doctype": "Workspace", "filters": [["name", "in", ["CRM"]]]},
]
