from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

from datetime import datetime
from dateutil.relativedelta import relativedelta


class Appointment(models.Model):
    _name = 'appointment.appointment'
    _description = 'Appointment'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Reference', readonly=True, copy=False,
    default=lambda self: 'New')
    partner_id = fields.Many2one('res.partner', string='Customer', required=True, tracking=True)
    service_id = fields.Many2one('appointment.service', string='Service', required=True)
    schedule_id = fields.Many2one('appointment.schedule', string='Schedule', required=True)
    date_start = fields.Datetime(string='Start', required=True, tracking=True)
    duration = fields.Float(string='Duration (hours)', compute='_compute_duration', store=True)
    date_end = fields.Datetime(string='End', compute='_compute_end', store=True)
    user_id = fields.Many2one('res.users', string='Internal User')
    state = fields.Selection([('draft','Draft'), ('confirmed','Confirmed'), ('done','Done'), ('cancelled','Cancelled')], default='draft', tracking=True)
    notes = fields.Text()
    employee_id = fields.Many2one('hr.employee', string='Specialist')

    @api.model_create_multi
    def create(self, vals_list):
        records = self.env['appointment.appointment']
        for vals in vals_list:
            
            partner_name = "Cliente"
            if vals.get('partner_id'):
                partner = self.env['res.partner'].browse(vals['partner_id'])
                partner_name = partner.name.replace(" ", "_")

          
            seq = self.env['ir.sequence'].next_by_code('appointment.seq') or '0001'

           
            vals['name'] = f"{partner_name.upper()}-{seq}"

            record = super(Appointment, self).create(vals)
            records += record
        return records


    @api.depends('service_id')
    def _compute_duration(self):
        for rec in self:
            rec.duration = rec.service_id.duration or 1.0


    @api.depends('date_start', 'duration')
    def _compute_end(self):
        for rec in self:
            if rec.date_start and rec.duration:
                rec.date_end = rec.date_start + relativedelta(hours=rec.duration)
            else:
                rec.date_end = rec.date_start


    def action_confirm(self):
        for rec in self:
            rec.state = 'confirmed'
            template = self.env.ref('appointment_manager.email_template_appointment_confirm', False)
            if template:
                template.sudo().send_mail(rec.id, force_send=True)


    def action_done(self):
        self.state = 'done'


    def action_cancel(self):
        self.state = 'cancelled'


    @api.constrains('date_start')
    def _check_date(self):
        for rec in self:
            if rec.date_start and rec.date_start < fields.Datetime.now():
            
                raise ValidationError(_('No se puede crear una cita en el pasado.'))
    @api.constrains('employee_id', 'date_start', 'date_end')
    def _check_overlap(self):
        for rec in self:
            overlapping = self.search([
                ('employee_id', '=', rec.employee_id.id),
                ('id', '!=', rec.id),
                ('state', 'in', ['draft', 'confirmed']),
                ('date_start', '<', rec.date_end),
                ('date_end', '>', rec.date_start),
            ])
            if overlapping:
                raise ValidationError(_('El empleado ya tiene una cita en este horario.'))