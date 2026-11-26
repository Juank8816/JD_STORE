from urllib.parse import urlencode
class WhatsAppLink:
    def __init__(self, phone): self.phone = phone
    def build(self, order, product, order_id):
        message = f'Hola JD_store! Pedido #{order_id}\nNombre: {order.name}\nCelular: {order.phone}\nGorra: {product.reference} - {product.name} - {product.color}\nVariante: {order.variant or "Sin especificar"}\nCantidad: {order.quantity}\nDeseo confirmar precio y disponibilidad.'
        return f'https://wa.me/{self.phone}?' + urlencode({'text':message})
