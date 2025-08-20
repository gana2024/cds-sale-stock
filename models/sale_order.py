# -*- coding: utf-8 -*-

##############################################################################
#    Copyright (c) 2021 CDS SRL. (http://codoos.com)
#    Maintainer: Eng.Ramadan Khalil (<rkhalil1990@gmail.com>)
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
##############################################################################

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

from odoo import models, fields, api
from odoo.exceptions import UserError

class SaleOrderExt(models.Model):
    _inherit = 'sale.order'

    training_tag_ids = fields.Many2many('sale.training.tag',string="Training Tags")

    stock_ready = fields.Boolean(string="Stock Ready",compute="_compute_stock_ready",store=True )
    customer_note = fields.Text(string="Customer Note")


    @api.depends('order_line.product_id', 'order_line.product_uom_qty')
    def _compute_stock_ready(self):
        for order in self:
            order.stock_ready = all(
                line.product_id.qty_available >= line.product_uom_qty
                for line in order.order_line
            )

    def action_confirm(self):
        for order in self:
            if order.env.user.has_group('cds_sale_stock.group_sales_trainee') and not order.stock_ready:
                raise UserError("Trainees cannot confirm orders when stock is not ready.")
        return super().action_confirm()

    def action_print_training_report(self):
        return self.env.ref(
            "cds_sale_stock.action_report_saleorder_training"
        ).report_action(self)


