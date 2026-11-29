from tasks import agregar_tarea, completar_tarea, pendientes, borrar_tarea
tareas = []
agregar_tarea(tareas, "Estudiar agentes cloud", "estudio")
agregar_tarea(tareas, "Preparar laboratorio", "laboratorio")
completar_tarea(tareas, 1)
print("Tareas pendientes:")
for tarea in pendientes(tareas):
 print(f'- {tarea["id"]}: {tarea["titulo"]} [{tarea["categoria"]}]')
print("Tareas pendientes de laboratorio:")
for tarea in pendientes(tareas, "Laboratorio"):
 print(f'- {tarea["id"]}: {tarea["titulo"]} [{tarea["categoria"]}]')
print("Eliminar tarea 2:")
borrar_tarea(tareas, 2)
print("Tareas pendientes:")
for tarea in pendientes(tareas):
 print(f'- {tarea["id"]}: {tarea["titulo"]} [{tarea["categoria"]}]')
