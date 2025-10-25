app_name = "freight_management"
app_title = "Freight Management"
app_publisher = "Orca Powers"
app_description = "Freight & logistics workflow for ERPNext"
app_email = "support@orcapowers.example"
app_license = "MIT"
required_apps = ["erpnext"]

# Include fixtures if you later export them with `bench export-fixtures`
# fixtures = ["Workspace", "Server Script", "Property Setter", "Client Script"]

# Desk Module
app_logo_url = "/assets/frappe/images/frappe-framework-logo.svg"

# Doc Events
doc_events = {
    "Delivery Note": {
        "on_submit": "freight_management.freight_management.doctype.delivery_trip.delivery_trip.auto_create_subcontractor_pi"
    }
}

# After Install hook to create custom fields etc.
after_install = "freight_management.setup.after_install.run"
