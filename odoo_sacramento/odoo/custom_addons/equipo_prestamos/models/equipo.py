from odoo import fields, models


class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo.inventario'
    _description = 'Equipo'
    _order = 'codigo, name'

    codigo = fields.Char(string='Código de inventario', required=True, copy=False)
    name = fields.Char(string='Nombre', required=True)
    marca_id = fields.Many2one('equipo.prestamos.marca', string='Marca')
    categoria_id = fields.Many2one('equipo.prestamos.categoria', string='Categoría')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'Mantenimiento'),
    ], string='Estado', default='disponible', required=True)
    descripcion = fields.Text(string='Descripción')
    etiqueta_ids = fields.Many2many(
        'equipo.prestamos.etiqueta',
        'equipo_inventario_etiqueta_rel',
        'equipo_id',
        'etiqueta_id',
        string='Etiquetas',
    )

    _sql_constraints = [
        ('codigo_unico', 'UNIQUE(codigo)', 'El código de inventario ya existe.'),
    ]
