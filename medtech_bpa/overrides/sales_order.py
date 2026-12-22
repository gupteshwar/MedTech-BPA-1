# import frappe
# from frappe import _
# from frappe.utils import flt
# from erpnext.selling.doctype.sales_order.sales_order import SalesOrder


# class CustomSalesOrder(SalesOrder):

#     def validate_sales_team(self, sales_team):
#         sales_team = [row for row in sales_team if row.sales_person]
#         sales_persons = [row.sales_person for row in sales_team]

#         if not sales_persons:
#             return

#         sales_person_status = frappe.db.get_all(
#             "Sales Person",
#             filters={"name": ["in", sales_persons]},
#             fields=["name", "enabled", "is_group", "commission_rate"],
#         )

#         inherited = set()
#         if any(not row.enabled for row in sales_person_status):
#             inherited = self.get_inherited_sales_persons()

#         for row in sales_person_status:
#             # Group Sales Person is allowed for Sales Order.
#             # Disabled Sales Person validation is retained.
#             if not row.enabled and row.name not in inherited:
#                 frappe.throw(
#                     _("Sales Person <b>{0}</b> is disabled.").format(row.name)
#                 )

#         seen = set()
#         for row in sales_team:
#             if row.sales_person in seen:
#                 frappe.throw(
#                     _("Sales Person {0} is repeated in the sales team.").format(
#                         frappe.bold(row.sales_person)
#                     )
#                 )

#             seen.add(row.sales_person)

#             if not 0 <= flt(row.allocated_percentage) <= 100:
#                 frappe.throw(
#                     _("Row #{0}: Contribution (%) must be between 0 and 100").format(
#                         row.idx
#                     )
#                 )

#         previous = self.get_doc_before_save()
#         previous_rows = {
#             row.name: row for row in previous.get("sales_team")
#         } if previous else {}

#         master_rates = {
#             row.name: flt(row.commission_rate)
#             for row in sales_person_status
#         }

#         return_rates = {}
#         if self.get("is_return") and self.get("return_against"):
#             source = frappe.get_doc(self.doctype, self.return_against)
#             return_rates = {
#                 row.sales_person: row.commission_rate
#                 for row in source.sales_team
#             }

#         for row in sales_team:
#             previous_row = previous_rows.get(row.name)

#             if previous_row and previous_row.sales_person == row.sales_person:
#                 commission_rate = previous_row.commission_rate
#             else:
#                 commission_rate = return_rates.get(
#                     row.sales_person,
#                     master_rates[row.sales_person]
#                 )

#             if any(
#                 not 0 <= flt(rate) <= 100
#                 for rate in (row.commission_rate, commission_rate)
#             ):
#                 frappe.throw(
#                     _("Row #{0}: Commission Rate must be between 0 and 100").format(
#                         row.idx
#                     )
#                 )

#             row.commission_rate = commission_rate
