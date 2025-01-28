from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import SessionLocal, engine, Base

app = FastAPI(title="API Productos")

Base.metadata.create_all(bind=engine)

# dependencia DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ======================
# ENDPOINTS RESTFUL
# ======================

@app.post("/productos", response_model=schemas.ProductoResponse)
def crear_producto(producto: schemas.ProductoCreate,
                   db: Session = Depends(get_db)):
    return crud.crear_producto(db, producto)


@app.get("/productos", response_model=list[schemas.ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return crud.obtener_productos(db)


@app.get("/productos/{producto_id}",
         response_model=schemas.ProductoResponse)
def obtener_producto(producto_id: int,
                     db: Session = Depends(get_db)):

    producto = crud.obtener_producto(db, producto_id)

    if not producto:
        raise HTTPException(status_code=404,
                            detail="Producto no encontrado")

    return producto


@app.put("/productos/{producto_id}",
         response_model=schemas.ProductoResponse)
def actualizar_producto(producto_id: int,
                        data: schemas.ProductoCreate,
                        db: Session = Depends(get_db)):

    producto = crud.actualizar_producto(db,
                                        producto_id,
                                        data)

    if not producto:
        raise HTTPException(status_code=404,
                            detail="Producto no encontrado")

    return producto


@app.post("/productos/bulk")
def cargar_productos(productos: list[schemas.ProductoCreate],
                     db: Session = Depends(get_db)):
    return [crud.crear_producto(db, p) for p in productos]

@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int,
                      db: Session = Depends(get_db)):

    producto = crud.eliminar_producto(db,
                                      producto_id)

    if not producto:
        raise HTTPException(status_code=404,
                            detail="Producto no encontrado")

    return {"mensaje": "Producto eliminado"}
