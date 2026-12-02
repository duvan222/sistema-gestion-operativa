# Estado de validación y TRL

La formulación ajustada establece TRL 3 estimado como punto de partida y TRL 4 como meta del proyecto: prototipo integrado validado en entorno controlado, con al menos 90 % de casos de prueba satisfactorios, SUS >= 68 y comparación con línea base.

TRL 5 se considera una extensión solicitada, no un logro declarado. Para evaluarlo debe probarse el prototipo integrado en un entorno relevante con un usuario/proceso representativo, datos ficticios o anonimizados, tareas definidas, mediciones, registro de defectos, evidencia y acta de validación.

Estado actual: código preparado para ejecución local; prueba end-to-end y validación con usuario pendientes. No presentar casos como aprobados hasta ejecutarlos.

## Funcionalidades presentes en el prototipo de demostración
- Panel con indicadores básicos.
- Registro y consulta de operaciones; cambio de estado e historial básico.
- Incidencias y cierre.
- Inventario con entradas/salidas y control de saldo.
- Reportes y exportación CSV.

## Funciones que deben completarse para corresponder plenamente a la formulación
- Autenticación y control de acceso por rol (RF-01).
- Administración de usuarios/roles (RF-02).
- Catálogo configurable de procesos y estados (RF-03).
- Ajustes de inventario y asociación completa a operación (RF-06).
- Asignación de incidencias por rol (RF-07).
- Todos los filtros requeridos (RF-09).
- Definición y comprobación de cinco indicadores (RF-10).
- Exportación PDF (RF-11).
- Notificación en pantalla de incidencias vencidas (RF-12, priorización Podría).
- RNF de seguridad, HTTPS, respaldos, compatibilidad y protección de datos.
