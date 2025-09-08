import frappe
import pdfplumber
import re

def extract_text_from_pdf(file_url):
    
    if file_url.startswith("/files/"):
        file_path = frappe.get_site_path("public", file_url.lstrip("/"))
    else:
        file_path = frappe.get_site_path(file_url.lstrip("/"))

    extracted_text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                extracted_text += page.extract_text() + "\n"

    return extracted_text



def parse_candidate_info(text):
    
    email = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    phone = re.search(r"\+?\d[\d -]{8,12}\d", text)

    
    name_line = ""
    for line in text.split("\n"):
        if line.strip():
            name_line = line.strip()
            break

    return {
        "applicant_name": name_line,
        "email_id": email.group(0) if email else "",
        "phone_number": phone.group(0) if phone else ""
    }


def update_job_applicant_from_resume(doc, method=None):
    
    if not doc.resume_attachment:
        return

    
    file_url = frappe.get_value("File", {"file_url": doc.resume_attachment}, "file_url")
    if not file_url:
        return

    text = extract_text_from_pdf(file_url)
    info = parse_candidate_info(text)

    
    if not doc.applicant_name:
        doc.applicant_name = info["applicant_name"]

    if not doc.email_id:
        doc.email_id = info["email_id"]

    if not doc.phone_number:
        doc.phone_number = info["phone_number"]

    
    if hasattr(doc, "cover_letter") and not doc.cover_letter:
        doc.cover_letter = text[:5000]  
