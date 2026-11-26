from ..domain.entities import Order
from ..domain.ports import CatalogRepository, OrderRepository, MessageLink
class CatalogService:
    def __init__(self, repository: CatalogRepository): self.repository = repository
    def list(self): return self.repository.list()
class OrderService:
    def __init__(self, catalog: CatalogRepository, orders: OrderRepository, messaging: MessageLink):
        self.catalog, self.orders, self.messaging = catalog, orders, messaging
    def create(self, data):
        order = Order.from_data(data)
        product = next((p for p in self.catalog.list() if p.reference == order.reference), None)
        if product is None: raise ValueError('Referencia no disponible')
        order_id = self.orders.save(order)
        return {'id': order_id, 'whatsapp': self.messaging.build(order, product, order_id)}
