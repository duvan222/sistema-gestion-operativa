# Sistema web de gestión y seguimiento de procesos operativos

Prototipo académico para el proyecto aplicado de Ingeniería de Sistemas: gestión y seguimiento de operaciones en organizaciones de servicios y operación de Quibdó, Chocó.

## Funcionalidades incluidas
- Panel de indicadores básicos.
- Registro, búsqueda y actualización de operaciones.
- Historial de trazabilidad de cambios de estado.
- Registro y cierre de incidencias, con vinculación opcional a una operación.
- Registro de entradas y salidas de inventario con validación de saldo.
- Reportes agrupados y exportación de operaciones a CSV.
- Base de datos SQLite creada automáticamente.

## Requisitos
- Python 3.10 o superior.
- Conexión a internet solo para instalar Flask.

## Instalación en Windows
1. Descomprime el proyecto en una carpeta.
2. Abre CMD o PowerShell dentro de esa carpeta.
3. Ejecuta: `python -m venv .venv`
4. Activa el entorno: ` .venv\Scripts\activate ` (PowerShell/CMD).
5. Instala: `pip install -r requirements.txt`
6. Inicia: `python app.py`
7. Abre el navegador en `http://127.0.0.1:5000`.

La base de datos se crea en `instance/gestion_operativa.db` al iniciar la aplicación.

## Prueba funcional rápida
1. Registra una operación de prueba con título, proceso y responsable.
2. En el listado, cambia el estado a “En proceso” y guarda. Abre el detalle y verifica el evento en el historial.
3. Registra una incidencia vinculada a la operación y ciérrala.
4. Registra una entrada de 10 unidades de un artículo.
5. Registra una salida de 3 unidades; confirma que el saldo sea 7.
6. Intenta una salida de 20 unidades; el sistema debe impedirla por saldo insuficiente.
7. Abre Reportes y exporta operaciones a CSV.
8. Visita `http://127.0.0.1:5000/health`; debe responder JSON con `status: ok`.

## Alcance y limitaciones
Este es un prototipo de validación académica, no un sistema productivo. No incluye autenticación, autorización por roles, cifrado de datos, copias de seguridad automatizadas, despliegue HTTPS ni protección contra todas las amenazas. Utilice exclusivamente datos ficticios en la demostración. Antes de usarlo con datos reales, deben implementarse controles de seguridad, roles, registro de auditoría reforzado, políticas de respaldo y despliegue seguro.

## GitHub
El código debe publicarse en un repositorio creado por el estudiante. Consulte `GUIA_GITHUB.md`. No se incluye una URL de repositorio porque aún no se ha creado ni publicado desde una cuenta autorizada.
