# Copyright (c) 2026, admin and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class InventoryItem(Document):
    def before_save(self):
        if self.current_stocks < 0:
            frappe.throw("Stock cannot be negative")
