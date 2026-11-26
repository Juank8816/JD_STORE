import os
from pathlib import Path
from flask import Flask
from .infrastructure.catalog import FileCatalog
from .infrastructure.sqlite_orders import SQLiteOrders
from .infrastructure.whatsapp import WhatsAppLink
from .application.services import CatalogService, OrderService
from .presentation.routes import create_routes
ROOT = Path(__file__).resolve().parent.parent
def create_app(db_path=None):
    frontend = ROOT/'frontend'
    app = Flask(__name__, static_folder=str(frontend), static_url_path='/web')
    app.config['MAX_CONTENT_LENGTH'] = 16384
    catalog = FileCatalog(frontend/'assets/gorras')
    orders = SQLiteOrders(db_path or os.environ.get('ORDER_DB_PATH') or ROOT/'pedidos.db')
    app.register_blueprint(create_routes(CatalogService(catalog),OrderService(catalog,orders,WhatsAppLink('573102132153'))))
    @app.get('/')
    def index(): return app.send_static_file('index.html')
    return app
