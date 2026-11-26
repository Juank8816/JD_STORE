from ..domain.entities import Product
class FileCatalog:
    def __init__(self, folder): self.folder = folder
    def list(self):
        products = []
        for path in sorted(self.folder.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in {'.jpg','.jpeg','.png','.webp'}: continue
            parts = path.stem.split(' - ',2)
            if len(parts)!=3: continue
            products.append(Product(*parts, path.relative_to(self.folder).as_posix()))
        return products
