# Freight Management (Frappe/ERPNext App)

A production-ready freight & logistics workflow app for ERPNext.

## Features
- Jobs (master), Job Containers (child), Delivery Trips, Shipment Costs, Freight Quotations
- Custom fields auto-created on install (Project Number, Subcontractor, Type of Cargo, etc.)
- Auto-create Subcontractor **Purchase Invoice** from **Delivery Note** on submit (optional, configurable)
- Delivery Note Summary (script report)
- Workspace, icons, and sensible defaults

## Requirements
- Frappe/ERPNext v14/v15 (tested with v15)
- Python 3.10+ (3.12 OK), Node 18+

## Install
```bash
# From your bench:
cd ~/frappe-bench
# Get the app (if you downloaded the ZIP, extract it into apps/ then run: bench setup requirements)
bench get-app freight_management path/to/freight_management
bench --site your.site.name install-app freight_management
bench --site your.site.name migrate
bench restart
```

## Uninstall
```bash
bench --site your.site.name uninstall-app freight_management
```

## Notes
- Custom fields are created during `after_install` and are idempotent.
- The subcontractor Purchase Invoice creation runs on Delivery Note submit if a `Subcontractor` is set on the linked Delivery Trip.
