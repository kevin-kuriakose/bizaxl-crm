import frappe
from frappe.model.document import Document


class BALead(Document):
    def validate(self):
        if self.converted and not self.customer:
            frappe.throw("Please link a Customer when marking lead as Converted.")

    def convert_to_customer(self):
        """Convert lead to customer."""
        if self.converted:
            frappe.throw("Lead is already converted.")
        customer = frappe.get_doc({
            "doctype": "BA Customer",
            "customer_name": self.company_name or self.lead_name,
            "customer_type": "Company" if self.company_name else "Individual",
            "mobile": self.mobile,
            "email": self.email,
        })
        customer.insert(ignore_permissions=True)
        self.converted = 1
        self.status = "Converted"
        self.customer = customer.name
        self.save()
        frappe.db.commit()
        return customer.name
