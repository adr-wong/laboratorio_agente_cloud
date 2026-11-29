import unittest
from tasks import agregar_tarea, completar_tarea, pendientes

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
   
if __name__ == "__main__":
 unittest.main()
