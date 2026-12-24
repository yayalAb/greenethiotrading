{
    'name': 'User Stamp',
    'version': '18.0.1.0.1',
    'category': 'Productivity',
    'summary': 'Adds a personal stamp image on users, next to the digital signature',
    'depends': ['base', 'sign_custom', 'outgoing_letters'],
    'data': [
        'views/res_users_views.xml',
        'report/outgoing_letter_report.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
