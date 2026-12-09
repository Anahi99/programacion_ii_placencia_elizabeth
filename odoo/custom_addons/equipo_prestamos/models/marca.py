from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo.prestamos.marca'
    _description = 'Marca de equipo'
    _order = 'name'

    name = fields.Char(string='Marca', required=True)
