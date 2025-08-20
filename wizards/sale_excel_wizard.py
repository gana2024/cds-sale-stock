# -*- coding: utf-8 -*-

##############################################################################
#    Copyright (c) 2021 CDS SRL. (http://codoos.com)
#    Maintainer: Eng.Ramadan Khalil (<rkhalil1990@gmail.com>)
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
##############################################################################



from odoo import api, fields, models, _
from odoo.exceptions import UserError
import io
import xlsxwriter
import base64

class SaleExcelWizard(models.TransientModel):
    _name = 'sale.excel.wizard'
    _description = 'Sales Order Excel Export Wizard'

    order_id = fields.Many2one('sale.order', string="Order", required=True)

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        active_id = self.env.context.get('active_id')
        if active_id:
            res['order_id'] = active_id
        return res

    def action_export_excel(self):
        if not self.order_id:
            raise UserError(_("No sales order selected."))

        order = self.order_id

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output)
        sheet = workbook.add_worksheet('Sales Order')

        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#CCCCCC',
            'align': 'center',
            'valign': 'vcenter',
            'border': 1
        })

        cell_format = workbook.add_format({
            'text_wrap': True,
            'valign': 'top',
            'border': 1
        })

        money_format = workbook.add_format({
            'num_format': '#,##0.00',
            'border': 1,
            'valign': 'top'
        })

        sheet.set_column('A:A', 15)  # Order
        sheet.set_column('B:B', 30)  # Customer
        sheet.set_column('C:C', 20)  # Date
        sheet.set_column('D:D', 15)  # Total
        sheet.set_column('E:E', 15)  # Stock Ready
        sheet.set_column('F:F', 40)  # Tags
        sheet.set_column('G:G', 20)  # Status

        headers = ["Order", "Customer", "Date", "Total", "Stock Ready", "Tags", "Status"]
        for col, head in enumerate(headers):
            sheet.write(0, col, head, header_format)

        tags = ", ".join(order.training_tag_ids.mapped('name')) if order.training_tag_ids else ''

        sheet.write(1, 0, order.name or '', cell_format)
        sheet.write(1, 1, order.partner_id.name or '', cell_format)
        sheet.write(1, 2, order.date_order.strftime('%Y-%m-%d') if order.date_order else '', cell_format)
        sheet.write(1, 3, order.amount_total, money_format)
        sheet.write(1, 4, 'Yes' if order.stock_ready else 'No', cell_format)
        sheet.write(1, 5, tags, cell_format)
        sheet.write(1, 6, order.state, cell_format)

        workbook.close()
        output.seek(0)

        file_data = base64.b64encode(output.read())
        file_name = f"{order.name}_export.xlsx"

        export = self.env['ir.attachment'].create({
            'name': file_name,
            'type': 'binary',
            'datas': file_data,
            'res_model': 'sale.order',
            'res_id': order.id,
            'mimetype': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        })

        return {
            'type': 'ir.actions.act_url',
            'url': f"/web/content/{export.id}?download=true",
            'target': 'self',
        }
