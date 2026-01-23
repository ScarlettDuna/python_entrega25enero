import csv
# Iniciamos el diccionario y arrays con los que vamos a trabajar durante todo el ejercicio
dict_notas_becas = {}
nombres = []
medias = []
# Lectura de los archivos de notas y becas
with (open("ej30notasdaw.csv", "r", encoding="utf-8", newline='') as notas,
      open("ej30becas.txt", "r", encoding="utf-8") as becas):
    reader = csv.reader(notas, delimiter=',')
    # para saltar el header
    next(reader)
    for row in reader:
        # Borrar espacios en blanco y normalizar nombres, Mayúscula inicial - resto minúscula
        alumno = row[0].strip().capitalize()
        nota_str = row[2].strip()
        try:
            if "," in nota_str: # Ignorar notas que en el decimal tenga coma en vez de punto
                continue
            nota_num = float(nota_str)
        except ValueError:
            continue # Si en vez de nota númerica hay texto - control de errores
        if alumno not in dict_notas_becas:
            dict_notas_becas[alumno] = {'notas': [nota_num]}
        else:
            dict_notas_becas[alumno]['notas'].append(nota_num)
    # Juntar con becas
    for linea in becas:
        beca = linea.split(':')
        # Borrar espacios en blanco y normalizar formato
        alumno = beca[0].strip().capitalize()
        estaBecado = beca[1].strip().upper()
        if alumno not in dict_notas_becas:
            continue
        else:
            dict_notas_becas[alumno]['becado'] = estaBecado

# Visualización de datos - Encabezado
print("Alumno -- Nota media -- Estado -- Beca")
# Generación de media por alumno
for nombre, datos in dict_notas_becas.items():
    media = round(sum(datos['notas']) / len(datos['notas']), 2)
    datos['media'] = media
    beca_status = " (Beca)" if datos.get('becado') == "SI" else ""
    nombres.append(nombre + beca_status)
    medias.append(media)
    # Asignar "aprobado" y "suspenso"
    if media >= 5:
        datos['estado'] = 'APROBADO'
    else:
        datos['estado'] = 'SUSPENSO'
    # Visualización de datos
    print(f"{nombre} -- {datos['media']} -- {datos['estado']} -- {datos.get('becado', 'NO')}")

# Creación de gráfico
import matplotlib.pyplot as plt
# Nombres (eje x) Media (eje y) Colores (verde - aprobado, rojo - suspenso)
colores = ['green' if m >= 5 else 'red' for m in medias]
plt.bar(nombres, medias, color=colores)
plt.xticks(rotation=45, ha='right')
# Línea horizontal en el 5
plt.axhline(y=5, color='black', linestyle='--')
plt.title('Calificaciones Finales por alumno - Arantxa Reinoso')
plt.tight_layout()
plt.savefig('notes_graph.png')
plt.show()

