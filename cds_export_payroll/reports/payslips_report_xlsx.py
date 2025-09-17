from odoo import http
from odoo.http import request
import io
import xlsxwriter
from ast import literal_eval
class XlsxPayslipReport(http.Controller):

    @http.route('/payslip/excel/reports/<string:payslip_ids>', type="http", auth="user")
    def download_payslip_excel_report(self, payslip_ids):

        payslip_ids = request.env['hr.payslip'].browse(literal_eval(payslip_ids))

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        worksheet = workbook.add_worksheet('Payslips')

        headers = ['Employee', 'Identification No', 'Net Wage']
        header_format = workbook.add_format({"bold": True, 'bg_color': '#D3D3D3', 'border': 1, 'align': 'center'})
        left_align_format = workbook.add_format({'align': 'left'})

        # Write headers to the first row
        for col_num, header in enumerate(headers):
            worksheet.write(0, col_num, header, header_format)

        # Write payslip data row by row
        row_num = 1
        for payslip in payslip_ids:
            worksheet.write(row_num, 0, payslip.employee_id.name, left_align_format)
            worksheet.write(row_num, 1, payslip.employee_id.identification_id if payslip.employee_id.identification_id else '', left_align_format)
            worksheet.write(row_num, 2, payslip.net_wage, left_align_format)
            row_num += 1

        workbook.close()
        output.seek(0)

        return request.make_response(
            output.read(),
            headers=[
                ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                ('Content-Disposition', 'attachment; filename="Payslip Report.xlsx"')
            ]
        )
