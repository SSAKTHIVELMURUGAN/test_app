from frappe.model.rename_doc import update_document_title


def execute():
	# if frappe.db.exists("DocType", "IOCL Fuel Cards"):
	# 	frappe.rename_doc(
	# 		doctype="DocType", old="IOCL Fuel Ca	rds", new="Fuel Cards", force=True, ignore_if_exists=True
	# 	)
	update_document_title(
		doctype="DocType", docname="renamed", name="wefwfwfwfe", enqueue=True
	)