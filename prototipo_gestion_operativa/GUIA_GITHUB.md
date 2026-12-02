# Publicar el prototipo en GitHub

1. Ingrese a https://github.com e inicie sesión.
2. Seleccione **New repository**.
3. Nombre sugerido: `sistema-gestion-operativa-quibdo`.
4. Seleccione **Public** si el tutor debe acceder sin permisos especiales; no suba información personal, contraseñas ni datos reales.
5. Cree el repositorio vacío (sin README, porque este proyecto ya lo contiene).
6. Descargue/descomprima el ZIP del proyecto y abra la carpeta en el equipo.
7. En la página del repositorio, seleccione **Add file → Upload files**.
8. Arrastre los archivos y carpetas del proyecto (app.py, templates, static, README.md, requirements.txt, .gitignore, etc.). No suba la carpeta `instance` ni la base de datos con registros.
9. Escriba el mensaje `Publicación inicial del prototipo funcional` y seleccione **Commit changes**.
10. Copie la dirección del repositorio desde la barra del navegador. Esa es la URL que debe entregar al tutor.

## Opción con Git (si está instalado)
Dentro de la carpeta del proyecto:

```bash
git init
git add .
git commit -m "Publicación inicial del prototipo funcional"
git branch -M main
git remote add origin https://github.com/USUARIO/sistema-gestion-operativa-quibdo.git
git push -u origin main
```

Reemplace `USUARIO` por su nombre de usuario real de GitHub. No utilice la URL de ejemplo como si fuera un repositorio ya existente.
