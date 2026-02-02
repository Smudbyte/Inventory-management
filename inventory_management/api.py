import frappe

@frappe.whitelist()
def test_background_job():
    return {
        "status": "success",
        "message": "API is working"
    }
