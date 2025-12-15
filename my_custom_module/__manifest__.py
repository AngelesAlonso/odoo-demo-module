{
    'name': "My Custom Module",
    'version': '1.0',
    'author': "María Ángeles Alonso",
    'category': 'Tools',
    'summary': "Un módulo de ejemplo creado para prácticas ERP-CRM",
    'description': """
        Este módulo demuestra la estructura básica de un módulo en Odoo.
        Incluye un modelo simple y una vista formulario/lista.
    """,
    'depends': ['base'],
    'data': [
        'views/my_model_view.xml',
    ],
    'installable': True,
    'application': False,
}
