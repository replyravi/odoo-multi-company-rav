{
    'name': 'Multi Company RAV',
    'summary': """Multi Company RAV - Custom BigSF for Multiple Companies""",
    'description': """
        Multi Company RAV allows you to set custom BigSF for different companies in Odoo.
        Each company can have its own unique BigSF that appears in the browser tab.
        This module extends the company settings to include BigSF upload functionality.
    """,
    'sequence': -1,
    'version': '18.0.1.0.0',
    'category': 'Website',
    'author': 'Software Reply',
    'website': 'cooltraderreply@gmail.com',
    'maintainer': 'Software Reply',
    'support': 'cooltraderreply@gmail.com',
    'module_type': 'industries',
    'price': '9.99',
    'currency': 'EUR',
    'depends': ['base', 'web'],
    'data': [
        'views/views.xml',
        'views/custom_bigsf_template.xml',
        # 'security/ir.model.access.csv',
    ],
    'images': ['static/description/main.PNG'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
} 