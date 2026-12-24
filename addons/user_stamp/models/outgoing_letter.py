# -*- coding: utf-8 -*-
from odoo import api, fields, models


class OutgoingLetter(models.Model):
    _inherit = 'outgoing.letter'

    approver_stamp = fields.Binary(
        string='Approver Stamp', compute='_compute_approver_stamp')

    @api.depends('approved_by_id', 'state', 'write_uid', 'create_uid')
    def _compute_approver_stamp(self):
        # Same approver resolution as outgoing_letters._compute_approver_info
        for letter in self:
            approver = letter.approved_by_id or (letter.state in (
                'approved', 'printable') and (letter.write_uid or letter.create_uid))
            letter.approver_stamp = approver.sudo().user_stamp if approver else False
