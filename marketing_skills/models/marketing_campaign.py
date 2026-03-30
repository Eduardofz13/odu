from odoo import api, fields, models


class MarketingCampaign(models.Model):
    _name = 'marketing.campaign'
    _description = 'Marketing Campaign'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_start desc, name'

    name = fields.Char(
        string='Campaign Name', required=True, tracking=True, translate=True,
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('done', 'Done'),
    ], string='Status', default='draft', required=True, tracking=True)
    skill_ids = fields.Many2many(
        'marketing.skill', 'marketing_campaign_skill_rel',
        'campaign_id', 'skill_id',
        string='Skills Used',
    )
    channel_ids = fields.Many2many(
        'marketing.channel', 'marketing_campaign_channel_rel',
        'campaign_id', 'channel_id',
        string='Channels',
    )
    date_start = fields.Date(string='Start Date', tracking=True)
    date_end = fields.Date(string='End Date', tracking=True)
    responsible_id = fields.Many2one(
        'res.users', string='Responsible',
        default=lambda self: self.env.user, tracking=True,
    )
    description = fields.Html(string='Description', translate=True)
    objective = fields.Text(string='Objective')
    budget = fields.Float(string='Budget')
    currency_id = fields.Many2one(
        'res.currency', string='Currency',
        default=lambda self: self.env.company.currency_id,
    )
    notes = fields.Text(string='Internal Notes')
    skill_count = fields.Integer(
        string='Number of Skills', compute='_compute_skill_count',
    )
    channel_count = fields.Integer(
        string='Number of Channels', compute='_compute_channel_count',
    )

    @api.depends('skill_ids')
    def _compute_skill_count(self):
        for campaign in self:
            campaign.skill_count = len(campaign.skill_ids)

    @api.depends('channel_ids')
    def _compute_channel_count(self):
        for campaign in self:
            campaign.channel_count = len(campaign.channel_ids)

    def action_draft(self):
        self.write({'state': 'draft'})

    def action_activate(self):
        self.write({'state': 'active'})

    def action_pause(self):
        self.write({'state': 'paused'})

    def action_done(self):
        self.write({'state': 'done'})
