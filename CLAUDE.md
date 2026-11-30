# Recursero del Departamento Judicial Avellaneda-Lanús

Página web institucional elaborada por la Comisión de Familia del Colegio de la Magistratura y la Función Judicial de Avellaneda-Lanús. Reúne los recursos de Avellaneda, Lanús, Provincia de Buenos Aires y Nación para su uso por los juzgados y organismos del departamento.

## Estado actual
- `index.html`: página completa (buscador, Enviar un oficio, Turnos y feria, Correos, Más). HTML, CSS y JS en un solo archivo, sin dependencias.
- `data/data.json`: todos los datos (272 recursos, vías de oficio, correos, turnos, dispositivo dual, SPB, documentos, fuentes, registro). Se genera desde el Excel con `herramientas/export_app.py`.
- `data/RECURSERO INTEGRAL ... .xlsx`: copia maestra de los datos.
- `data/MAPA RECURSERO ... .csv`: puntos del mapa de Google My Maps.
- `logo.png`: sello del Colegio.
- Mapa publicado: https://www.google.com/maps/d/viewer?mid=1LoWx6VOnpTh5_OFYM_G00oGp9GIVKmg
- El modo edición de la versión anterior usaba la base de datos de Claude (`window.claude`); en GitHub Pages no existe y la página funciona sin él.

## Próximos pasos
1. Publicar en GitHub Pages (rama `main`, carpeta raíz).
2. Mover los datos a una planilla de Google publicada como CSV, para que la Comisión actualice sin tocar código, y hacer que la página la lea al cargar (con `data/data.json` como respaldo si la planilla no responde).
3. Reemplazar el modo edición de Claude por el flujo de la planilla.
4. Opcional: dominio propio.

## Criterios
- Tono institucional, sin coloquialismos.
- Colores por jurisdicción: Avellaneda verde #2E7D32, Lanús celeste #1E9BD7, Provincia fucsia #E81F76, Nación gris #5F6B7A, Departamento Judicial azul #1F3864. Dato a verificar en rojo.
- No publicar datos personales no institucionales (por ejemplo, celulares del personal policial), contraseñas ni usuarios de sistemas.
- La lista de datos a verificar no se muestra al público.
- Oficios: la Municipalidad de Avellaneda (todas sus áreas) y su Servicio Local reciben solo por domicilio electrónico 30999001315-demandas-oficios@acuerdo3989.notificaciones; la Municipalidad de Lanús y los hospitales provinciales, por correo.
