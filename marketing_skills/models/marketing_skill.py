from odoo import api, fields, models


class MarketingSkill(models.Model):
    _name = 'marketing.skill'
    _description = 'Marketing Skill'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'category_id, sequence, name'

    name = fields.Char(
        string='Skill Name', required=True, tracking=True, translate=True,
    )
    technical_name = fields.Char(
        string='Technical Name',
        help='Slug identifier (e.g., page-cro, email-sequence)',
    )
    category_id = fields.Many2one(
        'marketing.skill.category', string='Category',
        required=True, tracking=True, ondelete='restrict',
    )
    description = fields.Html(
        string='Description', translate=True,
        help='Detailed description and instructions for this skill',
    )
    trigger_phrases = fields.Text(
        string='Trigger Phrases',
        help='Keywords and phrases that indicate when to use this skill',
    )
    related_skill_ids = fields.Many2many(
        'marketing.skill', 'marketing_skill_rel',
        'skill_id', 'related_skill_id',
        string='Related Skills',
    )
    difficulty = fields.Selection([
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ], string='Difficulty', default='intermediate', tracking=True)
    sequence = fields.Integer(string='Sequence', default=10)
    color = fields.Integer(string='Color Index')
    active = fields.Boolean(string='Active', default=True)
    campaign_ids = fields.Many2many(
        'marketing.campaign', 'marketing_campaign_skill_rel',
        'skill_id', 'campaign_id',
        string='Campaigns',
    )
    campaign_count = fields.Integer(
        string='Number of Campaigns', compute='_compute_campaign_count',
    )

    @api.depends('campaign_ids')
    def _compute_campaign_count(self):
        for skill in self:
            skill.campaign_count = len(skill.campaign_ids)

    def action_view_campaigns(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': f'Campaigns using {self.name}',
            'res_model': 'marketing.campaign',
            'view_mode': 'tree,form,kanban',
            'domain': [('skill_ids', 'in', self.id)],
        }
