{
    'name': 'Marketing Skills',
    'version': '19.0.1.0.0',
    'category': 'Marketing',
    'summary': 'Marketing skills management system inspired by AI agent marketing automation',
    'description': """
Marketing Skills for Odoo 19
============================

A comprehensive marketing skills management module that helps teams organize,
track, and execute marketing strategies across multiple channels.

Features:
- 34 pre-loaded marketing skills across 7 categories
- Campaign management with skill and channel assignment
- Marketing channel tracking (organic, paid, email, social, referral)
- Kanban, list, and form views for all resources
- Security groups for users and managers

Categories:
- SEO & Content
- CRO (Conversion Rate Optimization)
- Copywriting & Content
- Paid & Measurement
- Growth & Retention
- Sales & RevOps
- Strategy & Research

Inspired by the Marketing Skills for AI Agents project.
    """,
    'author': 'ODU',
    'website': 'https://github.com/eduardofz13/odu',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'mail',
    ],
    'data': [
        'security/marketing_skills_security.xml',
        'security/ir.model.access.csv',
        'views/marketing_skill_category_views.xml',
        'views/marketing_skill_views.xml',
        'views/marketing_campaign_views.xml',
        'views/marketing_channel_views.xml',
        'views/marketing_menus.xml',
        'data/marketing_skill_category_data.xml',
        'data/marketing_skill_data.xml',
    ],
    'demo': [
        'demo/marketing_demo.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
