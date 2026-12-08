{
    'name': "Cursos de Sacramento",
    'summary': "Gestión de participantes, cursos, grados y responsables",
    'description': "Registro y administración de participantes, cursos, grados y responsables de los cursos.",
    'author': "Alison",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.4',
    'license': 'LGPL-3',
    'application': True,

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/equipo_views.xml',
        'views/views.xml',
        'views/prestamo_view.xml',
        'views/equipos_app_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

