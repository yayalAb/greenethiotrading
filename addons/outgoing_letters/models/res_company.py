# -*- coding: utf-8 -*-
from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    company_name_am = fields.Char(
        string='Company Name (Amharic)',
        help='Amharic company name used in outgoing letters and reports.')
    company_stamp = fields.Binary(
        string='Company Stamp',
        help='Company Stamp for the company, used in outgoing letters and reports.')

    def write(self, vals):
        res = super().write(vals)
        if 'company_name_am' in vals:
            Letter = self.env['outgoing.letter']
            draft_letters = Letter.search([
                ('company_id', 'in', self.ids),
                ('state', '=', 'draft'),
            ])
            for letter in draft_letters:
                letter.letter_header = Letter._get_company_header(letter.company_id)
        return res
