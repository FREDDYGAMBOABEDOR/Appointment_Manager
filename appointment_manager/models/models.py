# from odoo import models, fields, api


# class app_pruebas/appointment_manager(models.Model):
#     _name = 'app_pruebas/appointment_manager.app_pruebas/appointment_manager'
#     _description = 'app_pruebas/appointment_manager.app_pruebas/appointment_manager'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

