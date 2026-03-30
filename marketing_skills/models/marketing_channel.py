from odoo import fields, models


class MarketingChannel(models.Model):
    _name = 'marketing.channel'
    _description = 'Marketing Channel'
    _order = 'sequence, name'

    name = fields.Char(
        string='Channel Name', required=True, translate=True,
    )
    channel_type = fields.Selection([
        ('organic', 'Organic'),
        ('paid', 'Paid'),
        ('email', 'Email'),
        ('social', 'Social Media'),
        ('referral', 'Referral'),
        ('direct', 'Direct'),
        ('content', 'Content'),
    ], string='Channel Type', required=True)
    description = fields.Text(string='Description', translate=True)
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    campaign_ids = fields.Many2many(
        'marketing.campaign', 'marketing_campaign_channel_rel',
        'channel_id', 'campaign_id',
        string='Campaigns',
    )
    campaign_count = fields.Integer(
        string='Number of Campaigns', compute='_compute_campaign_count',
    )

    def _compute_campaign_count(self):
        for channel in self:
            channel.campaign_count = len(channel.campaign_ids)
