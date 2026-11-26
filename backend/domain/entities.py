from dataclasses import dataclass
import re
@dataclass(frozen=True)
class Product:
    reference: str
    name: str
    color: str
    image: str
@dataclass(frozen=True)
class Order:
    name: str
    phone: str
    reference: str
    quantity: int
    variant: str
    @classmethod
    def from_data(cls, data):
        if not isinstance(data, dict): raise ValueError('Datos inválidos')
        def field(key):
            value = data.get(key, '')
            if not isinstance(value, str): raise ValueError('Datos inválidos')
            return value.strip()
        name, phone, ref, variant = (field(k) for k in ('name','phone','reference','variant'))
        qty = data.get('quantity')
        if not name or len(name)>100 or not re.fullmatch(r'\+?[0-9]{7,15}',phone) or type(qty) is not int or not 1<=qty<=99 or len(variant)>80 or data.get('consent') is not True:
            raise ValueError('Revisa nombre, celular, cantidad y autorización.')
        return cls(name,phone,ref,qty,variant)
