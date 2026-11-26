from ..domain.entities import Product
# Referencias retiradas del catálogo, sin eliminar imágenes originales.
EXCLUDED = {
    ('JD-077', 'Cali Kon100Tex'), ('JD-078', 'Cali Kon100Tex'),
    ('JD-101', 'Cali Kon100Tex'), ('JD-095', 'Cali Kon100Tex'),
    ('JD-096', 'Cali Kon100Tex'), ('JD-097', 'Cali Kon100Tex'),
    ('JD-102', 'Cali'), ('JD-098', 'Cali'),
}
class FileCatalog:
    def __init__(self, folder): self.folder = folder
    def list(self):
        products = []
        for path in sorted(self.folder.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in {'.jpg','.jpeg','.png','.webp'}: continue
            parts = path.stem.split(' - ',2)
            if len(parts)!=3: continue
            if (parts[0], parts[1]) in EXCLUDED: continue
            products.append(Product(*parts, path.relative_to(self.folder).as_posix()))
        return products
