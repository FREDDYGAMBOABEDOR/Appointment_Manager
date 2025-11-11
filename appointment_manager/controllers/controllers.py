# from odoo import http


# class AppPruebas/appointmentManager(http.Controller):
#     @http.route('/app_pruebas/appointment_manager/app_pruebas/appointment_manager', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/app_pruebas/appointment_manager/app_pruebas/appointment_manager/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('app_pruebas/appointment_manager.listing', {
#             'root': '/app_pruebas/appointment_manager/app_pruebas/appointment_manager',
#             'objects': http.request.env['app_pruebas/appointment_manager.app_pruebas/appointment_manager'].search([]),
#         })

#     @http.route('/app_pruebas/appointment_manager/app_pruebas/appointment_manager/objects/<model("app_pruebas/appointment_manager.app_pruebas/appointment_manager"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('app_pruebas/appointment_manager.object', {
#             'object': obj
#         })

