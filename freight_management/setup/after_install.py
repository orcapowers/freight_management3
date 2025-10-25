import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def run():
    # Create custom fields idempotently
    custom_fields = {
        "Sales Order": [
            dict(fieldname="project_number", label="Project Number", fieldtype="Data", insert_after="delivery_date"),
            dict(fieldname="customer_contact_person", label="Customer Contact Person", fieldtype="Link", options="Contact", insert_after="project_number"),
            dict(fieldname="type_of_cargo", label="Type of Cargo", fieldtype="Select", options="Sea\nAir\nLand", insert_after="customer_contact_person"),
        ],
        "Delivery Note": [
            dict(fieldname="physical_delivery_note_no", label="Physical Delivery Note No", fieldtype="Data", insert_after="set_target_warehouse"),
            dict(fieldname="subcontractor", label="Subcontractor", fieldtype="Link", options="Supplier", insert_after="customer_name"),
        ],
        "Purchase Invoice": [
            dict(fieldname="linked_delivery_trip", label="Linked Delivery Trip", fieldtype="Link", options="Delivery Trip", insert_after="is_subcontracted"),
        ],
    }
    create_custom_fields(custom_fields, update=True)