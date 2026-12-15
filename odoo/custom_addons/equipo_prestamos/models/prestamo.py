
# models/prestamo.py
from odoo import fields, models


class Prestamo(models.Model):
    _name = 'equipo.prestamos.prestamo'
    _description = 'Préstamo de equipo'
    _order = 'fecha_prestamo desc, id desc'

    equipo_id = fields.Many2one(
        comodel_name='equipo.prestamos.equipo.inventario',
        string='Equipo',
        required=True,
        ondelete='restrict',
        index=True,
    )

    codigo_equipo = fields.Char(
        string='Código de inventario',
        related='equipo_id.codigo',
        readonly=True,
    )

    solicitante_id = fields.Many2one(
        comodel_name='res.partner',
        string='Solicitante',
        required=True,
        ondelete='restrict',
        index=True,
    )

    fecha_prestamo = fields.Date(
        string='Fecha de préstamo',
        default=fields.Date.context_today,
        required=True,
    )

    fecha_devolucion_esperada = fields.Date(
        string='Devolución esperada'
    )

    fecha_devolucion_real = fields.Date(
        string='Devolución real'
    )

    estado = fields.Selection(
        [
            ('activo', 'Activo'),
            ('devuelto', 'Devuelto'),
            ('atrasado', 'Atrasado'),
        ],
        string='Estado',
        default='activo',
        required=True,
    )

    etiqueta_ids = fields.Many2many(
        comodel_name='equipo.prestamos.etiqueta',
        relation='equipo_prestamos_equipo_etiqueta_rel',
        column1='prestamo_id',
        column2='etiqueta_id',
        string='Etiqueta',
    )

    dias_atraso = fields.Integer(
        string='Días de atraso',
        default=0,
    )
