import frappe
def execute(filters=None):
    filters = filters or {}
    columns = [
        {"fieldname": "name", "label": "Lead", "fieldtype": "Link", "options": "BA Lead", "width": 160},
        {"fieldname": "lead_name", "label": "Name", "fieldtype": "Data", "width": 180},
        {"fieldname": "company_name", "label": "Company", "fieldtype": "Data", "width": 160},
        {"fieldname": "source", "label": "Source", "fieldtype": "Data", "width": 120},
        {"fieldname": "status", "label": "Status", "fieldtype": "Data", "width": 100},
        {"fieldname": "lead_owner", "label": "Owner", "fieldtype": "Data", "width": 140},
        {"fieldname": "creation", "label": "Created", "fieldtype": "Date", "width": 100},
    ]
    conditions = "WHERE 1=1"
    values = {}
    if filters.get("status"):
        conditions += " AND status = %(status)s"
        values["status"] = filters["status"]
    if filters.get("lead_owner"):
        conditions += " AND lead_owner = %(lead_owner)s"
        values["lead_owner"] = filters["lead_owner"]
    data = frappe.db.sql(f"""
        SELECT name, lead_name, company_name, source,
               status, lead_owner, DATE(creation) as creation
        FROM `tabBA Lead`
        {conditions}
        ORDER BY creation DESC
    """, values, as_dict=True)
    return columns, data
