import frappe

def execute():
    
    fields = ["applicant_name", "email_id", "phone_number"]

    for fieldname in fields:
        if not frappe.db.exists(
            "Property Setter",
            {"doc_type": "Job Applicant", "field_name": fieldname, "property": "reqd"}
        ):
            frappe.get_doc({
                "doctype": "Property Setter",
                "doc_type": "Job Applicant",
                "doctype_or_field": "DocField",
                "field_name": fieldname,
                "property": "reqd",
                "property_type": "Check",
                "value": "0"
            }).insert()

    frappe.clear_cache(doctype="Job Applicant")
