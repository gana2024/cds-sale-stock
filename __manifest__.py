# -*- coding: utf-8 -*-
{
    'name': "CDS Sale Stock",
    'summary': """
    """,
    'description': """
    """,
    'author': "CDS Solutions SRL",
    'website': "www.cdsegypt.com",
    'contributors': [
        'Ramadan Khalil <rkhalil1990@gmail.com>',
    ],
    'version': '0.1',
    'depends': ['base','sale','sale_stock','stock','account','web'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'security/ir_rule.xml',
        'views/sale_training_tag_views.xml',
        'views/menu.xml',
        'views/sale_order.xml',
        'reports/report_actions.xml',
        'reports/report_sale_order_training.xml',
        'wizards/sale_excel_wizard.xml',
    ],
    'license': 'OPL-1',
    "pre_init_hook": None,
    "post_init_hook": None,
}
