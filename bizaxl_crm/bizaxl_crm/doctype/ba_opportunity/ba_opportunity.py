import frappe
from frappe.model.document import Document
from frappe.utils import flt


class BAOpportunity(Document):
    def validate(self):
        self.set_customer_name()
        self.calculate_amount()

    def set_customer_name(self):
        if self.opportunity_from == "Lead" and self.lead:
            self.customer_name = frappe.get_value("BA Lead", self.lead, "lead_name")
        elif self.opportunity_from == "Customer" and self.customer:
            self.customer_name = frappe.get_value("BA Customer", self.customer, "customer_name")

    def calculate_amount(self):
        total = sum(flt(item.qty) * flt(item.rate) for item in self.items)
        for item in self.items:
            item.amount = flt(item.qty) * flt(item.rate)
        self.opportunity_amount = total
        self.weighted_amount = total * flt(self.probability) / 100
