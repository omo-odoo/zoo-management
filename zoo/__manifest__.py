{
    'name': 'Zoo Management',
    'version': '1.0',
    'category': 'Custom',
    'summary': 'Manage animals and their veterinarians',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/zoo_animal_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
