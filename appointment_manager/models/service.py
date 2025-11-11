from odoo import models, fields


class AppointmentService(models.Model):
    _name = 'appointment.service'
    _description = 'Service provided'


    name = fields.Char(string='Service', required=True)
    duration = fields.Float(string='Duration (hours)', default=1.0)
    price = fields.Monetary(string='Price')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True,
    default=lambda self: self.env.company.currency_id)
    active = fields.Boolean(default=True)
    description = fields.Text()