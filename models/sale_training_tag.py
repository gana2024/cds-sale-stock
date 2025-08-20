# -*- coding: utf-8 -*-

##############################################################################
#    Copyright (c) 2021 CDS SRL. (http://codoos.com)
#    Maintainer: Eng.Ramadan Khalil (<rkhalil1990@gmail.com>)
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
##############################################################################

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError
from datetime import datetime, date

from odoo import models, fields

class SaleTrainingTag(models.Model):
    _name = 'sale.training.tag'
    _description = 'Sale Training Tag'
    _order = 'sequence, name'

    name = fields.Char(string="Tag Name", required=True)
    color = fields.Integer(string="Color")
    active = fields.Boolean(string="Active", default=True)
    sequence = fields.Integer(string="Sequence", default=10)

    order_count = fields.Integer(string="Orders", compute="_compute_order_count")

    def _compute_order_count(self):
        for tag in self:
            tag.order_count = self.env['sale.order'].search_count([('training_tag_ids', 'in', tag.ids)])

    def action_view_orders(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Sales Orders',
            'res_model': 'sale.order',
            'view_mode': 'tree,form',
            'domain': [('training_tag_ids', 'in', self.ids)],
        }





