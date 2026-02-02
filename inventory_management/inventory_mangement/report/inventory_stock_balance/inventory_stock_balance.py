import frappe

def execute(filters=None):
    columns = [
        {"label": "Item Name", "fieldname": "item_name", "fieldtype": "Data", "width": 150},
        {"label": "Item Code", "fieldname": "item_code", "fieldtype": "Data", "width": 120},
        {"label": "Current Stocks", "fieldname": "current_stocks", "fieldtype": "Int", "width": 120},
        {"label": "Reorder Level", "fieldname": "reorder_level", "fieldtype": "Int", "width": 120},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
    ]

    data = frappe.db.sql("""
        SELECT 
            item_name,
            item_code,
            current_stocks,
            reorder_level
        FROM `tabInventory Item`
        ORDER BY item_name
    """, as_dict=True)

    # Add computed Status field
    for d in data:
        d["status"] = "Low" if d["current_stocks"] < d["reorder_level"] else "OK"

    return columns, data
