from odoo import models, fields, api

class HrPayslip(models.Model):
    _inherit = 'hr.payslip'

    def payslip_xlsx_report(self):
        return {
            'type': 'ir.actions.act_url',
            'url': f'/payslip/excel/reports/{self.env.context.get("active_ids")}',
            'target': 'new'
        }