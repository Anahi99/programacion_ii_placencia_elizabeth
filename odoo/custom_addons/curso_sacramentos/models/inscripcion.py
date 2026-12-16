from odoo import fields, models


class Inscripcion(models.Model):
    _name = 'sacramentos.inscripcion'
    _description = 'Inscripción a un curso de sacramento'
    _rec_name = 'participante'
    _order = 'fecha_inscripcion desc, id desc'

    participante = fields.Char(string='Participante', required=True)
    cedula = fields.Char(string='Cédula')
    curso_id = fields.Many2one(
        'sacramentos.curso', string='Curso',
        required=True, ondelete='cascade', index=True,
    )
    fecha_inscripcion = fields.Date(
        string='Fecha de inscripción', default=fields.Date.context_today
    )
    estado = fields.Selection([
        ('pendiente', 'Pendiente'),
        ('aprobado', 'Aprobado'),
        ('retirado', 'Retirado'),
    ], string='Estado', default='pendiente', required=True)
    monto_pagado = fields.Float(string='Monto pagado (USD)', default=0.0)
    nota = fields.Float(string='Nota final (sobre 10)', default=0.0)
    asistencias = fields.Integer(string='Asistencias', default=0)