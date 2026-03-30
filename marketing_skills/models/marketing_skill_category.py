from odoo import api, fields, models


class MarketingSkillCategory(models.Model):
    _name = 'marketing.skill.category'
    _description = 'Marketing Skill Category'
    _order = 'sequence, name'

    name = fields.Char(string='Category Name', required=True, translate=True)
    code = fields.Char(string='Code', help='Short code for the category')
    description = fields.Text(string='Description', translate=True)
    sequence = fields.Integer(string='Sequence', default=10)
    color = fields.Integer(string='Color Index')
    active = fields.Boolean(string='Active', default=True)
    skill_ids = fields.One2many(
        'marketing.skill', 'category_id', string='Skills',
    )
    skill_count = fields.Integer(
        string='Number of Skills', compute='_compute_skill_count',
    )

    @api.depends('skill_ids')
    def _compute_skill_count(self):
        for category in self:
            category.skill_count = len(category.skill_ids)

    def action_view_skills(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.name,
            'res_model': 'marketing.skill',
            'view_mode': 'tree,form,kanban',
            'domain': [('category_id', '=', self.id)],
            'context': {'default_category_id': self.id},
        }
