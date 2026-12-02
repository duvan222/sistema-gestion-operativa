# Plan y registro de pruebas

**Estado:** casos preparados; ejecución con usuarios y entorno relevante pendiente de documentar. No registrar como aprobados sin ejecutar el prototipo.

| ID | Caso | Pasos | Resultado esperado | Evidencia a guardar |
|---|---|---|---|---|
| TC-01 | Inicio | Ejecutar app y abrir `/` | Panel carga y muestra métricas | Captura del panel |
| TC-02 | Crear operación | Completar título, proceso, responsable y guardar | Código OP y registro visible |
| TC-03 | Validación obligatorios | Enviar formulario sin título/proceso/responsable | No guarda y muestra validación |
| TC-04 | Actualizar estado | Cambiar Pendiente a En proceso | Estado actualizado y evento en historial |
| TC-05 | Trazabilidad | Abrir detalle de operación | Historial muestra evento, actor y fecha |
| TC-06 | Crear incidencia | Crear incidencia vinculada a OP | INC visible y relacionada |
| TC-07 | Cerrar incidencia | Seleccionar Cerrar | Estado Cerrada y fecha de cierre |
| TC-08 | Entrada inventario | Registrar 10 unidades de artículo ficticio | Saldo 10 |
| TC-09 | Salida inventario | Registrar salida de 3 unidades | Saldo 7 |
| TC-10 | Bloqueo de saldo | Intentar salida de 20 con saldo 7 | Movimiento rechazado; saldo sin cambios |
| TC-11 | Reporte | Abrir reportes | Conteos por estado y prioridad coherentes |
| TC-12 | Exportar CSV | Descargar CSV | Archivo abre y contiene encabezados y operaciones |
| TC-13 | Health check | Abrir `/health` | JSON con status `ok` |
| TC-14 | Persistencia | Reiniciar servidor y revisar registros | Datos SQLite permanecen |
| TC-15 | Validación con usuario | Usuario de organización ejecuta flujo representativo con datos ficticios | Observaciones y aceptación documentadas |

## Registro de ejecución
Completar por cada caso: fecha, ejecutor, versión/commit, entorno, resultado (Aprobado/Fallido/No ejecutado), defecto, corrección y enlace a evidencia.
