import frappe

def bulk_stock_update(purchase_order_name, action="add"):
    print(f"JOB STARTED → {purchase_order_name} ({action})")

    purchase_order = frappe.get_doc(
        "Inventory Purchase Order",
        purchase_order_name
    )

    for row in purchase_order.items:
        if not row.item or not row.quantity:
            continue

        item = frappe.get_doc("Inventory Item", row.item)
        current_stock = item.current_stocks or 0

        if action == "add":
            item.current_stocks = current_stock + row.quantity
        else:
            item.current_stocks = current_stock - row.quantity

        print(
            f"Updating {row.item}: {current_stock} → {item.current_stocks}"
        )

        item.save(ignore_permissions=True)

    frappe.db.commit()
    print("JOB COMPLETED")

# import frappe

# def bulk_stock_update(purchase_order_name, action="add"):
#     frappe.logger().info(
#         f"Bulk stock update started for {purchase_order_name} ({action})"
#     )

#     purchase_order = frappe.get_doc(
#         "Inventory Purchase Order",
#         purchase_order_name
#     )

#     for row in purchase_order.items:
#         if not row.item or not row.quantity:
#             continue

#         item = frappe.get_doc("Inventory Item", row.item)
#         current_stock = item.current_stocks or 0

#         if action == "add":
#             item.current_stocks = current_stock + row.quantity
#         elif action == "subtract":
#             item.current_stocks = current_stock - row.quantity

#         item.save(ignore_permissions=True)

#     frappe.db.commit()

#     frappe.logger().info(
#         f"Bulk stock update completed for {purchase_order_name}"
#     )
