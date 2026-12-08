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