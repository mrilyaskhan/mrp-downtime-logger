# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from datetime import timedelta


class MrpWorkcenter(models.Model):
    _inherit = 'mrp.workcenter'

    downtime_log_ids = fields.One2many('mrp.downtime.log', 'workcenter_id', string='Downtime Logs')
    total_downtime_hours = fields.Float(
        string='Total Downtime (last 30 days)',
        compute='_compute_oee',
    )
    oee_score = fields.Float(
        string='OEE / Availability % (last 30 days)',
        compute='_compute_oee',
        help='Availability = (Planned Hours - Downtime Hours) / Planned Hours × 100',
    )

    @api.depends('downtime_log_ids.duration_hours', 'downtime_log_ids.state')
    def _compute_oee(self):
        for wc in self:
            cutoff = fields.Datetime.now() - timedelta(days=30)
            logs = wc.downtime_log_ids.filtered(
                lambda l: l.state == 'resolved' and l.start_time >= cutoff
            )
            total_down = sum(logs.mapped('duration_hours'))
            wc.total_downtime_hours = total_down
            planned_hours = 30 * 8  # 8 hrs/day × 30 days
            availability = max(0, (planned_hours - total_down) / planned_hours * 100)
            wc.oee_score = round(availability, 1)
