# Copyright (c) 2026, dummy and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class renamed(Document):
	pass


from frappe.model.rename_doc import update_document_title


def execute():
	# if frappe.db.exists("DocType", "IOCL Fuel Cards"):
	# 	frappe.rename_doc(
	# 		doctype="DocType", old="IOCL Fuel Cards", new="Fuel Cards", force=True, ignore_if_exists=True
	# 	)
	update_document_title(
		doctype="DocType", docname="test rename", name="renamed", enqueue=True
	)
