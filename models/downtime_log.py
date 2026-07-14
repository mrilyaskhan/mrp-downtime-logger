# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class MrpDowntimeLog(models.Model):
    _name = 'mrp.downtime.log'
    _description = 'Machine Downtime Log'
    _inherit = ['mail.thread']
    _order = 'start_time desc'

    name = fields.Char(string='Reference', required=True, copy=False,
                       default=lambda self: _('New'))
    workcenter_id = fields.Many2one('mrp.workcenter', string='Work Center',
                                     required=True, tracking=True)
    production_id = fields.Many2one('mrp.production', string='Manufacturing Order (optional)')
    reason_category = fields.Selection([
        ('breakdown', 'Machine Breakdown'),
        ('power', 'Power Failure'),
        ('material', 'Material Shortage'),
        ('operator', 'Operator Absence'),
        ('setup', 'Setup & Changeover'),
        ('other', 'Other'),
    ], string='Reason', required=True, default='breakdown', tracking=True)
    description = fields.Text(string='Details')
    start_time = fields.Datetime(string='Start Time', required=True,
                                  default=fields.Datetime.now)
    end_time = fields.Datetime(string='End Time')
    duration_hours = fields.Float(
        string='Duration (hours)', compute='_compute_duration', store=True,
    )
    production_loss = fields.Float(
        string='Production Loss (units)', compute='_compute_production_loss', store=True,
    )
    state = fields.Selection([
        ('ongoing', 'Ongoing'),
        ('resolved', 'Resolved'),
    ], string='Status', default='ongoing', tracking=True)
    reported_by = fields.Many2one('res.users', string='Reported By',
                                   default=lambda self: self.env.user)

    @api.depends('start_time', 'end_time')
    def _compute_duration(self):
        for log in self:
            if log.start_time and log.end_time:
                delta = log.end_time - log.start_time
                log.duration_hours = delta.total_seconds() / 3600.0
            else:
                log.duration_hours = 0.0

    @api.depends('duration_hours', 'workcenter_id')
    def _compute_production_loss(self):
        for log in self:
            capacity = log.workcenter_id.capacity if log.workcenter_id else 1.0
            log.production_loss = log.duration_hours * capacity

    def action_resolve(self):
        for log in self:
            if not log.end_time:
                log.end_time = fields.Datetime.now()
            log.state = 'resolved'
            log.message_post(
                body=_("Downtime resolved by %s. Duration: %.2f hours.") % (
                    self.env.user.name, log.duration_hours
                )
            )

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env['ir.sequence']
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = seq.next_by_code('mrp.downtime.log') or _('New')
        return super().create(vals_list)

    @api.model
    def _cron_weekly_report(self):
        """Send weekly downtime summary to Production Managers."""
        from datetime import timedelta
        today = fields.Date.context_today(self)
        week_ago = fields.Datetime.now() - timedelta(days=7)
        logs = self.search([('start_time', '>=', week_ago), ('state', '=', 'resolved')])
        if not logs:
            return
        total_hours = sum(logs.mapped('duration_hours'))
        managers = self.env.ref('mrp.group_mrp_manager').users
        for manager in managers:
            self.env['mail.message'].create({
                'message_type': 'comment',
                'body': _(
                    "<b>Weekly Downtime Report</b><br/>"
                    "Total downtime events: %(count)s<br/>"
                    "Total hours lost: %(hours).2f hrs<br/>"
                    "Top reason: %(reason)s"
                ) % {
                    'count': len(logs),
                    'hours': total_hours,
                    'reason': logs[0].reason_category if logs else _('N/A'),
                },
                'partner_ids': [manager.partner_id.id],
                'res_id': 0,
                'model': 'mrp.downtime.log',
            })
