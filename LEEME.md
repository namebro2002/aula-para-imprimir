# Fábrica de fichas para imprimir

Todos los días elige temas, crea las fichas, vuelve a resolverlas para comprobar las respuestas, arma la web y la publica.

## Puesta en marcha (una sola vez)
1. Subir esta carpeta a un repositorio de GitHub. La tarea diaria ya está en `.github/workflows/diario.yml`.
2. En GitHub, pestaña Actions, ejecutar "Fábrica diaria" una vez. Eso crea la rama `web`, que tiene solo la página terminada.
3. En Cloudflare, Workers y Pages: crear un proyecto conectado a este repositorio, con la rama de producción `web`, sin comando de compilación. Después, agregar el dominio aulaparaimprimir.com al proyecto.
4. En Google Search Console, agregar el dominio y enviar `sitemap.xml`.
5. Para que elija según las visitas, guardar en GitHub los secretos `GSC_SITIO` (ej.: `sc-domain:midominio.com`) y `GSC_CREDENCIALES` (el JSON de una cuenta de servicio con acceso de lectura).

## Archivos
- `config.json`: nombre, dominio y fichas por día.
- `temas.json`: temas de las sopas de letras. Un tema nuevo entra solo en la cola.
- `estado.json`: lo ya publicado. No borrar.
- `resumen.md`: resumen; los lunes llega como aviso de GitHub.
