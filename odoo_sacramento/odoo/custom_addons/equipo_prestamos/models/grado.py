from odoo import fields, models


class Grado(models.Model):
    _name = 'equipo.marcas'
    _description = 'Grado'
    _order = 'name'

    name = fields.Char(string='Nombre del grado', required=True)
    codigo = fields.Char(string='Código')
    descripcion = fields.Char(string='Descripción')