import frappe

def execute(filters=None):
    columns = [
        {"label":"Posting Date","fieldname":"posting_date","fieldtype":"Date","width":100},
        {"label":"Delivery Note","fieldname":"name","fieldtype":"Link","options":"Delivery Note","width":140},
        {"label":"Customer","fieldname":"customer","fieldtype":"Link","options":"Customer","width":160},
        {"label":"Project Number","fieldname":"project_number","fieldtype":"Data","width":140},
        {"label":"Total Qty","fieldname":"total_qty","fieldtype":"Float","width":100},
    ]

    data = frappe.db.sql("""
        SELECT dn.posting_date, dn.name, dn.customer,
               so.project_number as project_number,
               dn.total_qty
        FROM `tabDelivery Note` dn
        LEFT JOIN `tabSales Order` so ON so.name = dn.items_parent
        ORDER BY dn.posting_date DESC
    """, as_dict=True)

    return columns, data
