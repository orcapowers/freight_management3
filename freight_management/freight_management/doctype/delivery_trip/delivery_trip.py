import frappe
from frappe.model.document import Document

class DeliveryTrip(Document):
    pass

def auto_create_subcontractor_pi(doc, method=None):
    """Create a Subcontractor Purchase Invoice from Delivery Note if Delivery Trip has a Subcontractor."""
    try:
        # Find a Delivery Trip linked to this DN
        trip = frappe.get_all("Delivery Trip", filters={"linked_delivery_note": doc.name}, fields=["name","subcontractor"])
        if not trip:
            return
        trip = trip[0]
        if not trip.get("subcontractor"):
            return

        # Create minimal Purchase Invoice
        pi = frappe.new_doc("Purchase Invoice")
        pi.supplier = trip["subcontractor"]
        pi.posting_date = frappe.utils.nowdate()
        pi.set("items", [{
            "item_name": "Subcontracted Delivery Service",
            "description": f"Delivery charges for Delivery Note {doc.name}",
            "qty": 1, "uom": "Nos", "rate": 0
        }])
        pi.linked_delivery_trip = trip["name"]
        pi.insert(ignore_permissions=True)
        frappe.msgprint(f"Subcontractor Purchase Invoice {pi.name} created for {trip['subcontractor']}", alert=True)
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Freight Management: auto_create_subcontractor_pi")
