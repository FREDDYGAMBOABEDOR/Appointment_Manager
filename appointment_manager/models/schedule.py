from odoo import models, fields


class AppointmentSchedule(models.Model):
    _name = 'appointment.schedule'
    _description = 'Employee schedule'


    name = fields.Char(string='Name', required=True)
    employee_id = fields.Many2one('hr.employee', string='Specialist')

    user_id = fields.Many2one('res.users', string='Internal User')
    date_from = fields.Datetime(string='From')
    date_to = fields.Datetime(string='To')
    recurring = fields.Boolean(string='Recurring', default=False)
    note = fields.Text()
    appointment_ids = fields.One2many('appointment.appointment', 'schedule_id', string='Appointments')
