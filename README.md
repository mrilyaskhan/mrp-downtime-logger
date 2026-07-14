# Machine Downtime Logger — Odoo 18 Module

A custom Odoo module that logs **unplanned machine downtime** on the shop
floor, automatically computes production loss, and tracks **OEE
(Overall Equipment Effectiveness)** per work center.

![Machine Downtime Logger Screenshot](static/description/screenshot.png)

## 🚀 Features

- Log every unplanned stop: start time, end time, reason category
- **Reason categories**: Breakdown / Power Failure / Material Shortage / Operator Absence / Setup / Other
- **Duration** auto-computed in hours
- **Production Loss** auto-computed (work center capacity × downtime hours)
- Optional link to a Manufacturing Order
- **OEE / Availability %** computed per work center (last 30 days)
- **Bar chart dashboard**: downtime hours by work center and reason
- **Active Downtime** dashboard: ongoing stops with one-click resolve
- Weekly downtime summary report to Production Manager (cron)

## 🧩 Why this module?

Neither Odoo Community nor Enterprise tracks **unplanned production
downtime**. Enterprise's Maintenance module handles planned maintenance
requests — not shop floor machine stops with production impact
calculation. This module fills that gap with a lightweight, practical
downtime register and OEE tracker.

## ⚙️ Installation

```bash
cp -r mrp_downtime_logger /path/to/odoo/addons/
# Odoo > Apps > Update Apps List > Install
# Manufacturing > Downtime > Downtime Log
```

## 🛠 Tech Stack

- Odoo 18 (Python, ORM, QWeb/XML views)
- `mrp` as base dependency
- Computed fields, graph views, `ir.cron` for weekly reports

## 📁 Module Structure

```
mrp_downtime_logger/
├── __init__.py
├── __manifest__.py
├── data/
│   └── downtime_cron.xml
├── models/
│   ├── __init__.py
│   ├── downtime_log.py
│   └── mrp_workcenter.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── downtime_log_views.xml
    └── downtime_menus.xml
```

## 👤 Author

**Ilyas Khan** — Odoo & Python Developer (4+ years experience)
Available for freelance Odoo customization, ERP integrations & automation.

## 📄 License

LGPL-3
