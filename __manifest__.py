# -*- coding: utf-8 -*-
{
    'name': 'Machine Downtime Logger',
    'version': '18.0.1.0.0',
    'category': 'Manufacturing',
    'summary': 'Log unplanned machine downtime, calculate production loss and OEE per work center',
    'description': """
Machine Downtime Logger
========================
Log every unplanned machine stop on the shop floor — breakdown, power
failure, material shortage, operator absence — and automatically compute
the production loss and OEE (Overall Equipment Effectiveness) score per
work center.

Features
--------
* Downtime log per Work Center: start time, end time, reason category
* Reason categories: Breakdown / Power Failure / Material Shortage /
  Operator Absence / Setup & Changeover / Other
* Duration auto-computed in hours and minutes
* Production Loss auto-computed (work center capacity × downtime hours)
* Optional link to a Manufacturing Order
* OEE Score per work center (Availability %)
* Dashboard: downtime frequency, total hours lost, top reason codes
* Weekly summary report auto-sent to Production Manager (cron)
    """,
    'author': 'Ilyas Khan',
    'website': 'https://github.com/',
    'license': 'LGPL-3',
    'depends': ['mrp'],
    'data': [
        'security/ir.model.access.csv',
        'data/downtime_cron.xml',
        'views/downtime_log_views.xml',
        'views/downtime_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
