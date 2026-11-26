import unittest, tempfile
from pathlib import Path
from backend.domain.entities import Product
from backend.application.services import OrderService
from backend.infrastructure.sqlite_orders import SQLiteOrders
from backend.infrastructure.whatsapp import WhatsAppLink
class Catalog:
    def list(self): return [Product('JD-001','Jordan','Azul','a.jpg')]
class Tests(unittest.TestCase):
    def test_order(self):
        with tempfile.TemporaryDirectory() as d:
            repo=SQLiteOrders(Path(d)/'test.db'); service=OrderService(Catalog(),repo,WhatsAppLink('573102132153'))
            data=dict(name='Prueba',phone='3000000000',reference='JD-001',quantity=1,variant='Azul',consent=True)
            self.assertEqual(service.create(data)['id'],1)
            for patch in ({'consent':False},{'quantity':0},{'reference':'INVALID'},{'phone':'abc'}):
                with self.assertRaises(ValueError): service.create(dict(data,**patch))
