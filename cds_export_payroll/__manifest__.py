# -*- coding: utf-8 -*-
{
    'name': "CDS HR Report",
    'summary': """
        HR Employee Reports
    """,
    'description': """
        This module adds functionality to generate Excel reports for employee data.
    """,
    'author': "CDS Solutions SRL",
    'website': "www.cdsegypt.com",
    'contributors': [
        'Ramadan Khalil <rkhalil1990@gmail.com>',
    ],
    'version': '15.0.0.1.0',
    'depends': ['hr', 'hr_payroll'],
    'license': 'OPL-1',
    'data': [
        'views/hr_payslip_view.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}