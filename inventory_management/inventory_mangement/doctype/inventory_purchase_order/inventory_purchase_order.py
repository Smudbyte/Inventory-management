import frappe
from frappe.model.document import Document

class InventoryPurchaseOrder(Document):

    def on_submit(self):
        frappe.enqueue(
            "inventory_management.inventory_mangement.stock_background_job.bulk_stock_update",
            queue="long",
            is_async=True,
            purchase_order_name=self.name,
            action="add"
        )

    def on_cancel(self):
        frappe.enqueue(
            "inventory_management.inventory_mangement.stock_background_job.bulk_stock_update",
            queue="long",
            is_async=True,
            purchase_order_name=self.name,
            action="subtract"
        )



# import frappe
# from frappe.model.document import Document

# class InventoryPurchaseOrder(Document):
#     def on_submit(self):
#         for row in self.items: 
#             item = frappe.get_doc("Item", row.item)
#             item.current_stock += row.quantity 
#             item.save() 
    
#     def on_cancel(self): 
#         for row in self.items: 
#             item = frappe.get_doc("Item", row.item) 
#             item.current_stock -= row.quantity 
#             item.save()