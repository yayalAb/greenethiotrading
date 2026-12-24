# -*- coding: utf-8 -*-
from odoo import fields, models


class ResUsers(models.Model):
    _inherit = 'res.users'

    user_stamp = fields.Binary(
        string='Stamp',
        copy=False,
        attachment=True,
        help='Personal stamp of the user, printed above the signature on letters.')

    @property
    def SELF_READABLE_FIELDS(self):
        return super().SELF_READABLE_FIELDS + ['user_stamp']

    @property
    def SELF_WRITEABLE_FIELDS(self):
        return super().SELF_WRITEABLE_FIELDS + ['user_stamp']
