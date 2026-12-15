#Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']

#recuperar datos de la base de datos
etiquetas=Etiqueta.search([])

#imprimir ids
etiquetas

etiquetas.ids

#Ver lista de un campo especifico 
etiquetas.mapped('name')

#tamaño de un arreglo de modelos
len(arreglo)
len(etiquetas)

#Filtrar datos de base de datos 
equipos.filtered(lambda e: e.estado == 'disponible')

#ordenar por un campo
#Borrar cachè de shell
env.cr.rollback()
env. invalidate_all () #luego volver a montar los modelos y consultar la base de datos

#------------------------------------------------------------------#
#para hacer grupos con la base de datos
a =Equipo.browse([1,2,3])
b =Equipo.browse([2,3])

#union
a | b
#interseccion 
a & b
#difernecia
a - b

#recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse (self.ids):
print ('prestamo equipo'+prestamo. equipo id. name)

Equipo=env[ 'equipo. prestamos. equipos'] equipos=Equipo. search ([])
for equipo in equipos:
        print ("Nombre del equipo: "+equipo. name)
            if (equipo.marca_id);
        print ("marca: "*equipo.marca_id.name)

# Contexto usuario
env.user.name

# Consulta de grupos de Usuarios
env.ref("base.group_user")

# Consulta de contexto
env.context
{"lang": "en_US", "tz": "Europe/Brussels", "uid": 1}

# sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

#consulta
for equipo in equipos:
...     print("Equipo nombre:", equipo.name)
...     print("Equipo codigo:", equipo.codigo)
... 
Equipo nombre: IMPRESORA INYECCIÓN DE TINTA
Equipo codigo: EQ-001
Equipo nombre: MONITOR LG 32 PULGADAS
Equipo codigo: EQ-002
Equipo nombre: LAPTOP AI
Equipo codigo: EQ-003

#consulta2

>>> for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
...     print("nombre equipo : ", equipo.name)
... 
nombre equipo :  MONITOR LG 32 PULGADAS
nombre equipo :  LAPTOP AI
nombre equipo :  IMPRESORA INYECCIÓN DE TINTA

#consulta 3
contar_equipos = Equipo.search_count([])
>>> print("cantidad equipos", contar_equipos)
cantidad equipos 3

>>> cantidad_equipos_disponibles = Equipo.search_count([('estado', '=', 'disponible')])
>>> print( "cantidad de equipos disponibles :", cantidad_equipos_disponibles)
cantidad de equipos disponibles : 0

cantidad_equipos_mantenimiento = Equipo.search_count([('estado', '=', 'mantenimiento')])
>>> print( "cantidad de equipos en mantenimientos :", cantidad_equipos_mantenimiento)
cantidad de equipos en mantenimientos : 0

#DOMINIOS DE RANGO
>>> Equipo.search_count([('estado', '=', 'disponible')])
3

>>> Equipo.search_count([('estado', '!=', 'disponible')])
4

>>> Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])
4

>>> Equipo.search_count([
...     ('estado', 'not in', ['disponible', 'mantenimiento'])
... ])
3


>>> Equipo.search_count([('name', 'like', 'MONI')])#solo mayuscula
1 
>>> Equipo.search_count([('name', 'not like', 'MONI')])
6
>>> Equipo.search_count([('name', 'ilike', 'moni')])
2
>>> Equipo.search_count([('name', 'not ilike', 'MONI')])
5


>>> equipos=Equipo.search_count([('id','>=', 3)])
>>> equipos
2

>>> equipos=Equipo.search_count([('id','>', 3)])
>>> equipos
1

>>> equipos=Equipo.search_count([('id','<=', 3)])
>>> equipos
3
>>> equipos=Equipo.search_count([('id','<', 3)])
>>> equipos
2


>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','impresora')])
>>> equipo
equipo.prestamos.equipo(2,)

>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','laptoop')])
>>> equipos
equipo.prestamos.equipo()

def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)


>>> equipos=dominio_equipos('Laptop')
>>> equipos
equipo.prestamos.equipo()

#------------------------------------------------------------------#
# Clase 12-09-2026 - Curso de Sacramento
# Consultas y operaciones con cursos, participantes, etiquetas y calificaciones

# Modelos del sistema de cursos de Sacramento
Curso = env['equipo.prestamos.equipo']
Participante = env['equipo.prestamos.cliente']
Grado = env['equipo.marcas']
Representante = env['equipo.prestamos.moto']
Etiqueta = env['equipo.prestamos.etiqueta']
Calificacion = env['equipo.prestamos.calificacion']
AnoElectivo = env['equipo.prestamos.ano.electivo']

# Contexto usuario
env.user.name

# Consulta de grupos de usuarios
env.ref("base.group_user")

# Consulta de contexto
env.context

# sudo - privilegios elevados
Participante.sudo().search_count([])

# Consultas de cursos
Curso.search([])

Curso.search([('name', '=', 'Primera Comunión')])

Curso.search([
    ('name', '=', 'Primera Comunión'),
    ('codigo', '=', 'CUR-001')
])

for curso in Curso.search([]):
    print("Curso nombre", curso.name)
    print("Curso codigo", curso.codigo)

# Consultas de participantes
Participante.search([])

Participante.search([('name', '=', 'Juan Pérez')])

Participante.search_count([])

# Búsquedas de texto: like distingue mayúsculas; ilike no distingue mayúsculas
Participante.search_count([('name', 'like', 'juan')])
Participante.search_count([('name', 'like', 'JUAN')])
Participante.search_count([('name', 'ilike', 'juan')])
Participante.search_count([('name', 'not ilike', 'juan')])
Participante.search_count([('name', 'not like', 'juan')])

# Consultas por rango de identificadores
Participante.search_count([('id', '>=', 3)])
Participante.search_count([('id', '<=', 3)])
Participante.search_count([('id', '<', 3)])
Participante.search_count([('id', '>', 3)])

# Operador OR: participantes con uno u otro nombre
Participante.search([
    '|',
    ('name', 'ilike', 'Juan'),
    ('name', 'ilike', 'María'),
])

# Dominio dinámico para consultar cursos
def dominio_cursos(nombre=None, codigo=None):
    filtro = []

    if nombre:
        filtro.append(('name', 'ilike', nombre))

    if codigo:
        filtro.append(('codigo', '=', codigo))

    return Curso.search(filtro)

# Crear etiquetas para clasificar cursos
Etiqueta.create([
    {
        'name': 'Primera Comunión',
        'codigo': 'SAC001',
        'descripcion': 'Curso de preparación para la Primera Comunión',
    },
    {
        'name': 'Confirmación',
        'codigo': 'SAC002',
        'descripcion': 'Curso de preparación para la Confirmación',
    },
])

# Actualizar el nombre de un curso usando su código
Curso.search([('codigo', '=', 'CUR-001')]).write({
    'name': 'Preparación para la Primera Comunión'
})

# Curso no tiene un campo de relacion con etiquetas; estas se crean por separado.

# Buscar y verificar una etiqueta antes de eliminarla.
etiqueta_para_eliminar = Etiqueta.search([('codigo', '=', 'SAC002')], limit=1)
etiqueta_para_eliminar
# Descomentar solo despues de verificar el registro:
# etiqueta_para_eliminar.unlink()

# Buscar y leer campos específicos; devuelve una lista de diccionarios
Participante.search_read(
    [],
    ['name', 'cedula', 'correo', 'telefono', 'fecha_inscripcion'],
)

# Consulta para Odoo shell; el modulo no incluye menu ni vista de calificaciones.
Calificacion._read_group(
    domain=[],
    groupby=['ano_electivo_id'],
    aggregates=['id:count'],
)

# Confirmar los cambios de la transacción en la base de datos
env.cr.commit()

#-----------------------------------------------------------------------------------------------------------------------------------------------#
 resultado = env['equipo.prestamos.prestamo']._read_group(    domain=[('estado', '!=', 'devuelto')],    groupby=['solicitante_id', 'fecha_prestamo:month'],    aggregates=['id:count'])
>>> resultado
[(res.partner(36,), datetime.date(2026, 12, 1), 1)]

>>> contador = env['equipo.prestamos.prestamo']._read_group(
...     domain=[('estado', '!=', 'devuelto')],
...     groupby=['solicitante_id', 'fecha_prestamo:month'],
...     aggregates=['id:count'],
... )
>>> contador
[(res.partner(36,), datetime.date(2026, 12, 1), 1)]
>>> 



Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:min','dias_atraso:min'])

>>> Prestamo = env['equipo.prestamos.prestamo']
>>> 'dias_atraso' in Prestamo._fields
True
>>> Prestamo._read_group(
...     domain=[('estado', '!=', 'devuelto')],
...     groupby=['solicitante_id', 'fecha_prestamo:month'],
...     aggregates=['id:count'],
... )
[(res.partner(1,), datetime.date(2026, 12, 1), 1), (res.partner(2,), datetime.date(2026, 12, 1), 1), (res.partner(6,), datetime.date(2026, 12, 1), 1)]
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:sum'],
... )
[(0,)]
>>> 
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:avg'],
... )
[(0.0,)]
>>> 
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:min'],
... )
[(0,)]
>>> 
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:max'],
... )
[(0,)]
>>>

exec(open('/home/alumnos/Documents/programacion_ii_placencia_elizabeth/odoo/custom_addons/equipo_prestamos/scripts/1_contar_equipos.py').read())
Equipos: 1
Préstamos: 1
Préstamos activos: 1

>>> exec(open('/home/alumnos/Documents/programacion_ii_placencia_elizabeth/odoo/custom_addons/equipo_prestamos/scripts/2_listar_equipos.py').read())
8 equipos registrados

Disponible (5)
  EQ-001 - IMPRESORA INYECCIÓN DE TINTA
  EQ004 - Impresora Canon
  EQ006 - Mouse inalámbrico
  EQ007 - Monitor Samsung
  MON4655 - MONITOR 24K
___===___
Prestado (1)
  EQ-003 - LAPTOP AI
___===___
Mantenimiento (2)
  EQ-002 - MONITOR LG 32 PULGADAS
  EQ005 - Teclado Logitech
___===___
>>> 
>>> exec(open('/home/alumnos/Documents/programacion_ii_placencia_elizabeth/odoo/custom_addons/equipo_prestamos/scripts/3_poblar_equipos.py').read())
EQ-010: creado
EQ-011: creado
EQ-012: creado
EQ-013: creado
EQ-014: creado

5 equipos nuevos.
Total en la base de datos: 13
>>> 
