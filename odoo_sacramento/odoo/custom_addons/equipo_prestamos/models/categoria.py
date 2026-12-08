from odoo import fields, models


class Categoria(models.Model):
    _name = 'equipo.prestamos.categoria'
    _description = 'Categoría de equipo'
    _order = 'name'

    name = fields.Char(string='Categoría', required=True)
