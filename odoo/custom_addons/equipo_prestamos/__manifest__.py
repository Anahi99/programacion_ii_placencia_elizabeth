
{
    'name': "Préstamos de Equipos",
    'summary': "Gestión de préstamos e inventario de equipos",
    'description': "Administración de equipos y préstamos.",
    'author': "Elizabeth",
    'website': "https://www.yourcompany.com",

    'category': 'Uncategorized',
    'version': '0.4',
    'license': 'LGPL-3',
    'application': True,
    'installable': True,

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/equipo_views.xml',
        'views/views.xml',
        'views/prestamo_view.xml',
        'views/equipos_app_views.xml',
    ],

    'demo': [
        'demo/demo.xml',
    ],
}

