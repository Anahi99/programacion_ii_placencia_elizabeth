from odoo import fields, models


class Calificacion(models.Model):
    _name = 'equipo.prestamos.calificacion'
    _description = 'Calificación'
    _order = 'ano_electivo_id desc, participante_id, curso_id'

    participante_id = fields.Many2one(
        'equipo.prestamos.cliente',
        string='Participante',
        required=True,
        ondelete='cascade',
    )

    curso_id = fields.Many2one(
        'equipo.prestamos.equipo',
        string='Curso',
        required=True,
        ondelete='restrict',
    )

    ano_electivo_id = fields.Many2one(
        'equipo.prestamos.ano.electivo',
        string='Año electivo',
        required=True,
        ondelete='restrict',
    )

    nota = fields.Float(
        string='Calificación',
        digits=(3, 2),
        required=True,
    )

    observacion = fields.Text(string='Observación')

    _sql_constraints = [
        (
            'nota_entre_cero_y_diez',
            'CHECK(nota >= 0 AND nota <= 10)',
            'La calificación debe estar entre 0 y 10.',
        ),
        (
            'calificacion_unica',
            'UNIQUE(participante_id, curso_id, ano_electivo_id)',
            'Ya existe una calificación para este participante, curso y año electivo.',
        ),
    ]