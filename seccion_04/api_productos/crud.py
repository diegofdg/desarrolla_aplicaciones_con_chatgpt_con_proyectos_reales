from sqlalchemy.orm import Session
import models
import schemas

def crear_producto(db: Session, producto: schemas.ProductoCreate):
    nuevo = models.Producto(**producto.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def obtener_productos(db: Session):
    return db.query(models.Producto).all()

def obtener_producto(db: Session, producto_id: int):
    return db.query(models.Producto)\
             .filter(models.Producto.id == producto_id)\
             .first()

def actualizar_producto(db: Session, producto_id: int, data: schemas.ProductoCreate):
    producto = obtener_producto(db, producto_id)

    if producto:
        for key, value in data.model_dump().items():
            setattr(producto, key, value)

        db.commit()
        db.refresh(producto)

    return producto

def eliminar_producto(db: Session, producto_id: int):
    producto = obtener_producto(db, producto_id)

    if producto:
        db.delete(producto)
        db.commit()

    return producto
