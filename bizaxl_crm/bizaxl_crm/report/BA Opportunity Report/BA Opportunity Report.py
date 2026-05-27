import frappe
from frappe.utils import flt
def execute(filters=None):
    filters = filters or {}
    columns = [
        {"fieldname": "name", "label": "Opportunity", "fieldtype": "Link", "options": "BA Opportunity", "width": 160},
        {"fieldname": "customer_name", "label": "Customer", "fieldtype": "Data", "width": 180},
        {"fieldname": "opportunity_amount", "label": "Amount", "fieldtype": "Currency", "width": 130},
        {"fieldname": "probability", "label": "Probability %", "fieldtype": "Float", "width": 110},
        {"fieldname": "weighted_amount", "label": "Weighted Amount", "fieldtype": "Currency", "width": 140},
        {"fieldname": "status", "label": "Status", "fieldtype": "Data", "width": 100},
        {"fieldname": "expected_closing", "label": "Expected Close", "fieldtype": "Date", "width": 120},
        {"fieldname": "opportunity_owner", "label": "Owner", "fieldtype": "Data", "width": 140},
    ]
    conditions = "WHERE 1=1"
    values = {}
    if filters.get("status"):
        conditions += " AND status = %(status)s"
        values["status"] = filters["status"]
    data = frappe.db.sql(f"""
        SELECT name, customer_name, opportunity_amount, probability,
               opportunity_amount * probability / 100 as weighted_amount,
               status, expected_closing, opportunity_owner
        FROM `tabBA Opportunity`
        {conditions}
        ORDER BY expected_closing
    """, values, as_dict=True)
    return columns, data
