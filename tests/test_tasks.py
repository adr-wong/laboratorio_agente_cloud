import unittest
from tasks import agregar_tarea, completar_tarea, pendientes, borrar_tarea

class TestTasks(unittest.TestCase):
 def test_agregar_tarea(self):
  tareas = []
  tarea = agregar_tarea(tareas, "Leer documentación")
  self.assertEqual(tarea["titulo"], "Leer documentación")
  self.assertFalse(tarea["completada"])
  self.assertTrue(tarea["categoria"])

 def test_agregar_tarea_con_categoria(self):
  tareas = []
  tarea = agregar_tarea(tareas, "Leer documentación", "  Estudio  ")
  self.assertEqual(tarea["categoria"], "Estudio")

 def test_agregar_tarea_categoria_vacia(self):
  tareas = []
  with self.assertRaises(ValueError):
   agregar_tarea(tareas, "Leer documentación", "   ")
  self.assertEqual(tareas, [])

 def test_pendientes_filtra_por_categoria(self):
  tareas = []
  agregar_tarea(tareas, "Practicar", "estudio")
  agregar_tarea(tareas, "Ordenar cables", "Laboratorio")
  agregar_tarea(tareas, "Repasar", "ESTUDIO")
  completar_tarea(tareas, 1)
  filtradas = pendientes(tareas, "estudio")
  self.assertEqual([t["titulo"] for t in filtradas], ["Repasar"])

 def test_pendientes_categoria_inexistente(self):
  tareas = []
  agregar_tarea(tareas, "Practicar", "estudio")
  agregar_tarea(tareas, "Ordenar cables", "laboratorio")
  self.assertEqual(pendientes(tareas, "deportes"), [])

 def test_pendientes_sin_categoria(self):
  tareas = []
  agregar_tarea(tareas, "Practicar", "estudio")
  agregar_tarea(tareas, "Ordenar cables", "laboratorio")
  self.assertEqual(len(pendientes(tareas)), 2)

 def test_completar_tarea(self):
  tareas = []
  agregar_tarea(tareas, "Practicar")
  completar_tarea(tareas, 1)
  self.assertEqual(pendientes(tareas), [])

 def test_borrar_tarea_por_id(self):
  tareas = []
  agregar_tarea(tareas, "Practicar", "estudio")
  agregar_tarea(tareas, "Ordenar cables", "laboratorio")
  eliminada = borrar_tarea(tareas, 1)
  self.assertEqual(eliminada["titulo"], "Practicar")
  self.assertEqual([t["id"] for t in tareas], [2])

 def test_borrar_tarea_sin_id(self):
  tareas = []
  agregar_tarea(tareas, "Practicar")
  with self.assertRaises(ValueError):
   borrar_tarea(tareas)
  self.assertEqual(len(tareas), 1)

 def test_borrar_tarea_id_invalido(self):
  tareas = []
  agregar_tarea(tareas, "Practicar")
  with self.assertRaises(ValueError):
   borrar_tarea(tareas, 99)
  self.assertEqual(len(tareas), 1)

 def test_ids_no_se_repiten_al_borrar(self):
  tareas = []
  agregar_tarea(tareas, "Practicar")
  agregar_tarea(tareas, "Ordenar cables")
  agregar_tarea(tareas, "Repasar")
  borrar_tarea(tareas, 2)
  nueva = agregar_tarea(tareas, "Descansar")
  self.assertEqual(nueva["id"], 4)
  self.assertEqual(len({t["id"] for t in tareas}), len(tareas))
   
if __name__ == "__main__":
 unittest.main()
