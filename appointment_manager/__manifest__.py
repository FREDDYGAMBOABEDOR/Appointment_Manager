{
    'name': "Appointment Manager",
    "category": "Productivity/Tools",
    "countries": ["ec"],
    'icon': '/appointment_manager/static/description/citas.jpg',
    "summary": "Gestión de citas y reservas para empleados y clientes",
    "description": "Módulo para gestionar servicios, horarios y reservas con calendario, notificaciones y dashboard básico.",

    'author': "Franklin Gamboa",
    'website': "https://www.yourcompany.com",
    "license": "LGPL-3",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',
    "depends": ["base", "mail", "calendar", "hr", "website"],
   
    'data': [
        "security/ir.model.access.csv",
        "views/menus.xml",
        "views/service_views.xml",
        "views/schedule_views.xml",
        "views/appointment_views.xml",
        "data/ir_sequence.xml",
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

