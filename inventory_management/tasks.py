import frappe

def check_low_stock_items():
    items = frappe.get_all(
        "Inventory Item",
        fields=[
            "item_name",
            "current_stocks",
            "reorder_level"
        ]
    )

    for item in items:
        if item.current_stocks < item.reorder_level:
            frappe.publish_realtime(
                event="low_stock_alert",
                message={
                    "title": "Low Stock Alert 🚨",
                    "item": item.item_name,
                    "current_stock": item.current_stocks,
                    "reorder_level": item.reorder_level
                },
                user="Administrator"
            )




