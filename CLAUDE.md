# Recursero del Departamento Judicial Avellaneda-Lanús

Página web institucional elaborada por la Comisión de Familia del Colegio de la Magistratura y la Función Judicial de Avellaneda-Lanús. Reúne los recursos de Avellaneda, Lanús, Provincia de Buenos Aires y Nación para su uso por los juzgados y organismos del departamento.

## Estado actual
- Publicada en GitHub Pages: https://recursero-avellaneda-lanus.github.io (organización `recursero-avellaneda-lanus`, repositorio `recursero-avellaneda-lanus.github.io`, rama `main`, carpeta raíz). La dirección no incluye nombres personales.
- `index.html`: página completa (buscador, Enviar un oficio, Turnos y feria, Correos, Más). HTML, CSS y JS en un solo archivo, sin dependencias.
- Recursos: la fuente única es `data/recursos.csv` (encabezados iguales a los de la constante `COLS` de `index.html`). La planilla de Google "Recursero Avellaneda-Lanús · Datos" dejó de usarse: lo que se edite ahí no se ve. Si el CSV falta o no tiene las columnas ID y Organismo / recurso, se usan los recursos de `data/data.json`.
- Cómo editar recursos: traer primero lo último de GitHub (`git pull`), editar el CSV respetando las comillas, no repetir ni reutilizar un ID (`R-###`), actualizar "Fecha del dato", y confirmar y subir. La página publicada se actualiza en 1 o 2 minutos. Todo lo que se sube es público y queda en el historial.
- `data/data.json`: respaldo de los recursos (copia del CSV, actualizada el 21/12/2026; al cambiar muchos recursos, volver a generarla) y fuente única de las demás secciones (vías de oficio, correos, turnos, dispositivo dual, documentos). Las hojas FUENTES y REGISTRO quedan solo en el Excel maestro (no se publican); en Documentos se publican solo guías, protocolos y mapas.
- Recursos judiciales: 36 dependencias del Poder Judicial tomadas de la Guía Judicial de la SCBA (R-273 a R-308). Las del Ministerio Público no se cargaron porque su mapa solo muestra los datos de a una dependencia, con reCAPTCHA.
- Servicio penitenciario (área propia, R-354 a R-412): 56 unidades y 3 alcaidías del SPB. Nombre, complejo, régimen y dirección salen de spb.gba.gob.ar (18/12/2026); teléfonos y correos, del informe SNEEP 2019, sin confirmar. La Unidad 29 figuraba en 2019 y no está en la lista oficial, por eso no se cargó. La tabla "Unidades del SPB" de la sección Más se quitó para no repetir datos.
- Recursero de la Municipalidad de Lanús (fuente RSJ26, PDF de septiembre de 2026): R-413 a R-440 y datos agregados a fichas existentes. Los celulares de funcionarios que trae ese PDF se cargaron por indicación expresa del responsable del sitio (21/12/2026). Por indicación del responsable del sitio, donde ese PDF difería de lo cargado prevaleció el PDF (sedes, teléfonos de fiscalías, autoridades). R-317 se unificó con R-316 (mismo lugar y contacto); ese ID no se reutiliza.
- Accesos directos: "Juzgados, fiscalías y defensorías" filtra jurisdicción Departamento Judicial; "Organismos provinciales y nacionales (informes y oficios)" muestra el resto del área de acceso a la justicia.
- "Ver en mapa": la búsqueda se arma con `mapAddr`/`mapQ` en `index.html`, que toman la primera dirección y quitan paréntesis, pisos y entrecalles. Las direcciones "Reservada" o "A confirmar" no muestran el botón.
- Sección Mapa (`#mapa`): mapa propio con Leaflet 1.9.4 (unpkg, con SRI) y OpenStreetMap; reemplaza al de My Maps, que mostraba el nombre de su autora. Toma la columna "Coordenadas" de `data/recursos.csv` ("-34.676354, -58.348411", formato que copia Google Maps; una sola columna para que Sheets no la convierta en número). Agrupa los recursos que comparten edificio. Coordenadas cargadas el 30/11/2026 con el normalizador georef (datos.gob.ar), Google Maps y OpenStreetMap: 221 de 240 direcciones; las restantes (intersecciones sin ubicar y hospitales lejanos) no aparecen en el mapa pero conservan "Ver en mapa".
- Mapa, cercanía: se puede escribir una dirección (se ubica con georef de datos.gob.ar y, si no, OpenStreetMap) o tocar el mapa para marcar un punto de referencia; muestra los 10 recursos más cercanos con los filtros elegidos (jurisdicción, área y palabra), con distancia en línea recta y enlace "Cómo llegar" a Google Maps. La pantalla pide no escribir nombres ni datos de la causa.
- Diseño: rediseño de Nicolás Fragnito (Space Grotesk, splash, órbita, animaciones GSAP desde cdnjs). Para cambiar el diseño, partir siempre del index.html publicado en GitHub, no de copias locales.
- Turnos y feria: debajo de Garantías y Asesoría de turno se muestra el teléfono, tomado de la ficha del organismo (`guardTel`). Los cronogramas de Familia y Garantías cargados son de 2026.
- `herramientas/export_app.py`: genera `data.json` desde el Excel maestro. No elimina los celulares personales de la columna Referentes; antes de volver a usarlo hay que agregarle ese filtro.
- El Excel maestro (`RECURSERO INTEGRAL ... .xlsx`) y el CSV del mapa quedan fuera del repositorio, como copia privada. El Excel contiene las hojas PERSONAL CRÍA. MUJER AV y DATOS A VERIFICAR, que no deben publicarse.
- `logo.png`: sello del Colegio.
- Mapa publicado: https://www.google.com/maps/d/viewer?mid=1LoWx6VOnpTh5_OFYM_G00oGp9GIVKmg
- El modo edición de la versión anterior (base de datos de Claude, `window.claude`) se quitó el 06/12/2026. Los recursos se editan solo en `data/recursos.csv`. La lista de datos a verificar no se muestra en la página.
- Actualización de archivos del sitio: subir los archivos por la web de GitHub (Add file > Upload files) y confirmar con Commit changes.

## Próximos pasos
1. Agregar a `export_app.py` el filtro de celulares personales en Referentes.
2. Revisar correos que podrían ser personales (por ejemplo, cuentas de Gmail, Yahoo o Hotmail con nombre de persona).
3. Opcional: llevar a CSV otras secciones (turnos, correos).
4. Opcional: dominio propio.

## Criterios
- Tono institucional, sin coloquialismos.
- Colores por jurisdicción: Avellaneda verde #2E7D32, Lanús celeste #1E9BD7, Provincia fucsia #E81F76, Nación gris #5F6B7A, Departamento Judicial azul #1F3864. Dato a verificar en rojo.
- No publicar datos personales no institucionales (por ejemplo, celulares del personal policial o de referentes), contraseñas ni usuarios de sistemas. Esto rige también para `data/recursos.csv`.
- La lista de datos a verificar no se muestra al público.
- Oficios: la Municipalidad de Avellaneda (todas sus áreas) y su Servicio Local reciben solo por domicilio electrónico 30999001315-demandas-oficios@acuerdo3989.notificaciones; la Municipalidad de Lanús y los hospitales provinciales, por correo.
