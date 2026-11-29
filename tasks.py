def agregar_tarea(tareas, titulo, categoria="general"):
 titulo = titulo.strip()
 if not titulo:
  raise ValueError("El título es obligatorio")
 categoria = categoria.strip()
 if not categoria:
  raise ValueError("La categoría es obligatoria")
 siguiente_id = max((t["id"] for t in tareas), default=0) + 1
 tarea = {"id": siguiente_id, "titulo": titulo, "categoria": categoria, "completada":False}
 tareas.append(tarea)
 return tarea

def completar_tarea(tareas, tarea_id):
 for tarea in tareas:
  if tarea["id"] == tarea_id:
   tarea["completada"] = True
   return tarea
 raise ValueError("Tarea no encontrada")

def borrar_tarea(tareas, tarea_id=None):
 if tarea_id is None:
  raise ValueError("El ID es obligatorio")
 for indice, tarea in enumerate(tareas):
  if tarea["id"] == tarea_id:
   return tareas.pop(indice)
 raise ValueError("Tarea no encontrada")

def pendientes(tareas, categoria=None):
 categoria_buscada = categoria.strip().lower() if categoria is not None else None
 return [
  t for t in tareas
  if not t["completada"]
  and (categoria_buscada is None or t["categoria"].lower() == categoria_buscada)
 ]
