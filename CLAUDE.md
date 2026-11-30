# Recursero del Departamento Judicial Avellaneda-Lanús

Página web institucional elaborada por la Comisión de Familia del Colegio de la Magistratura y la Función Judicial de Avellaneda-Lanús. Reúne los recursos de Avellaneda, Lanús, Provincia de Buenos Aires y Nación para su uso por los juzgados y organismos del departamento.

## Estado actual
- Publicada en GitHub Pages: https://recursero-avellaneda-lanus.github.io (organización `recursero-avellaneda-lanus`, repositorio `recursero-avellaneda-lanus.github.io`, rama `main`, carpeta raíz). La dirección no incluye nombres personales.
- `index.html`: página completa (buscador, Enviar un oficio, Turnos y feria, Correos, Más). HTML, CSS y JS en un solo archivo, sin dependencias.
- Recursos: al cargar, la página lee la planilla de Google "Recursero Avellaneda-Lanús · Datos", publicada como CSV (constante `SHEET_CSV_URL` en `index.html`). Si la planilla no responde en 8 segundos o no tiene las columnas ID y Organismo / recurso, usa los recursos de `data/data.json`. Los encabezados de la planilla deben coincidir con los de la constante `COLS`.
- La planilla es privada (solo la edita la titular); lo publicado es una copia CSV de solo lectura. Los cambios se ven en la página en unos 5 minutos. Todo lo que se escriba en esa pestaña queda público.
- `data/data.json`: respaldo de los recursos y fuente única de las demás secciones (vías de oficio, correos, turnos, dispositivo dual, SPB, documentos, fuentes, registro). Esas secciones no se actualizan desde la planilla: hay que subir un `data.json` nuevo.
- `herramientas/export_app.py`: genera `data.json` desde el Excel maestro. No elimina los celulares personales de la columna Referentes; antes de volver a usarlo hay que agregarle ese filtro.
- El Excel maestro (`RECURSERO INTEGRAL ... .xlsx`) y el CSV del mapa quedan fuera del repositorio, como copia privada. El Excel contiene las hojas PERSONAL CRÍA. MUJER AV y DATOS A VERIFICAR, que no deben publicarse.
- `logo.png`: sello del Colegio.
- Mapa publicado: https://www.google.com/maps/d/viewer?mid=1LoWx6VOnpTh5_OFYM_G00oGp9GIVKmg
- El modo edición de la versión anterior usaba la base de datos de Claude (`window.claude`); en GitHub Pages no existe y la página funciona sin él. La lista de datos a verificar solo se genera en ese modo.
- Actualización de archivos del sitio: subir los archivos por la web de GitHub (Add file > Upload files) y confirmar con Commit changes.

## Próximos pasos
1. Reemplazar el modo edición de Claude por el flujo de la planilla y quitar el código que ya no se usa.
2. Agregar a `export_app.py` el filtro de celulares personales en Referentes.
3. Revisar correos que podrían ser personales (por ejemplo, cuentas de Gmail, Yahoo o Hotmail con nombre de persona).
4. Opcional: llevar a la planilla otras secciones (turnos, correos).
5. Opcional: dominio propio.

## Criterios
- Tono institucional, sin coloquialismos.
- Colores por jurisdicción: Avellaneda verde #2E7D32, Lanús celeste #1E9BD7, Provincia fucsia #E81F76, Nación gris #5F6B7A, Departamento Judicial azul #1F3864. Dato a verificar en rojo.
- No publicar datos personales no institucionales (por ejemplo, celulares del personal policial o de referentes), contraseñas ni usuarios de sistemas. Esto rige también para la planilla publicada.
- La lista de datos a verificar no se muestra al público.
- Oficios: la Municipalidad de Avellaneda (todas sus áreas) y su Servicio Local reciben solo por domicilio electrónico 30999001315-demandas-oficios@acuerdo3989.notificaciones; la Municipalidad de Lanús y los hospitales provinciales, por correo.
