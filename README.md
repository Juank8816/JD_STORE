JD_store — catálogo organizado por carpetas.
Ejecutar INICIAR.cmd en Windows o instalar requirements.txt y ejecutar python app.py.
Abrir http://127.0.0.1:5000.
Las fotos sin marca identificable por nombre se encuentran en Sin clasificar. Los precios y colores se confirman por WhatsApp. No se incluyen videos, bolsas ni cajas de embalaje.

PUBLICACIÓN EN INTERNET (Render)
1. Crear un repositorio GitHub y subir el contenido de JD_store_SOLID (app.py debe quedar en la raíz).
2. En Render, New > Web Service, conectar el repositorio, seleccionar Python.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn --bind 0.0.0.0:$PORT app:app
5. Health Check Path: /api/health. Seleccionar plan disponible y desplegar.
6. Copiar la URL HTTPS asignada por Render y compartirla.
El plan gratuito puede suspenderse por inactividad y no conserva SQLite tras reinicios o despliegues. Para conservar pedidos, usar un disco persistente en un plan compatible y configurar ORDER_DB_PATH=/var/data/pedidos.db, o migrar a una base persistente. No subir archivos de pedidos a GitHub.
En red local: ejecutar INICIAR.cmd, consultar ipconfig y abrir http://IP_DEL_PC:5000 desde otro equipo en la misma red. No abrir el puerto al internet público.
