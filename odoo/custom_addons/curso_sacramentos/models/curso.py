from odoo import fields, models


class Curso(models.Model):
    _name = 'sacramentos.curso'
    _description = 'Curso de Sacramento'
    _order = 'fecha_inicio desc, id desc'

    name = fields.Char(string='Nombre del curso', required=True)
    sacramento = fields.Selection([
        ('bautismo', 'Bautismo'),
        ('comunion', 'Primera Comunión'),
        ('confirmacion', 'Confirmación'),
        ('matrimonio', 'Matrimonio'),
    ], string='Sacramento', required=True)
    catequista = fields.Char(string='Catequista')
    fecha_inicio = fields.Date(string='Fecha de inicio')
    cupo = fields.Integer(string='Cupo máximo', default=20)
    costo = fields.Float(string='Costo del curso (USD)', default=0.0)
    estado = fields.Selection([
        ('abierto', 'Abierto'),
        ('en_curso', 'En curso'),
        ('finalizado', 'Finalizado'),
    ], string='Estado', default='abierto', required=True)
    inscripcion_ids = fields.One2many(
        'sacramentos.inscripcion', 'curso_id', string='Inscripciones'
    )