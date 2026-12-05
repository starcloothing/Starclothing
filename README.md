# STARCLOTHING · Catálogo

Catálogo estático con 57 productos organizados en 7 categorías y pedidos por WhatsApp.

## Abrir el catálogo

Abrí `index.html` o `catalogo.html` en un navegador. Conservá la carpeta `assets/` junto a los archivos: todas las imágenes se cargan localmente. No requiere instalar dependencias.

## Archivos

- `index.html`: estructura de la web.
- `styles.css`: diseño responsive.
- `app.js`: búsqueda, filtros, fichas y selección de productos.
- `productos.json`: datos editables de productos y configuración.
- `productos.js`: copia de datos que permite abrir la web sin servidor.
- `assets/`: imágenes locales de productos, logo y packs.
- `catalogo.html`: HTML con estilos, JavaScript y datos incorporados; utiliza las mismas imágenes locales.
- `actualizar_catalogo.py`: regenera `productos.js` y `catalogo.html` tras editar los datos o el diseño.

## Actualizar

1. Editá `productos.json` para modificar nombres, precios, variantes, imágenes o el WhatsApp en `store.whatsapp`.
2. Ejecutá `python actualizar_catalogo.py` con Python 3.
3. Subí los archivos modificados al repositorio.

Las rutas de imágenes deben empezar con `assets/`. Los campos `source` y `url` conservan referencias a la tienda de origen; no se utilizan para descargar las fotos al navegar.

## Pedidos

Cada ficha permite elegir talle y cantidad y abrir WhatsApp con un mensaje listo. “Mi selección” reúne varias prendas y calcula el subtotal sin envío. El visitante envía el mensaje; la disponibilidad, entrega y pago se confirman por privado.

## Publicación

El repositorio contiene los archivos del catálogo. GitHub Pages u otro hosting estático se configura por separado. La Tiendanube original no se modifica.

## Datos exportados

Fotografía del catálogo público del 4 de diciembre de 2026: 57 productos, 7 categorías. No se sincroniza con Tiendanube. Los talles se conservan tal como estaban publicados, incluido XL. `stock: null` indica que no se publicó una cantidad.

No incluye checkout, cobros automáticos, clientes ni pedidos del administrador de Tiendanube.

