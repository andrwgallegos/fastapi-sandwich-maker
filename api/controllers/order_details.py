from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from ..models import models


def create(db: Session, order_detail):
    order = db.query(models.Order).filter(models.Order.id == order_detail.order_id).first()
    sandwich = db.query(models.Sandwich).filter(models.Sandwich.id == order_detail.sandwich_id).first()

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    if sandwich is None:
        raise HTTPException(status_code=404, detail="Sandwich not found")

    db_order_detail = models.OrderDetail(
        order_id=order_detail.order_id,
        sandwich_id=order_detail.sandwich_id,
        amount=order_detail.amount
    )
    db.add(db_order_detail)
    db.commit()
    db.refresh(db_order_detail)
    return db_order_detail


def read_all(db: Session):
    return db.query(models.OrderDetail).all()


def read_one(db: Session, order_detail_id: int):
    return db.query(models.OrderDetail).filter(
        models.OrderDetail.id == order_detail_id
    ).first()


def update(db: Session, order_detail_id: int, order_detail):
    update_data = order_detail.model_dump(exclude_unset=True)

    if "order_id" in update_data:
        order = db.query(models.Order).filter(models.Order.id == update_data["order_id"]).first()
        if order is None:
            raise HTTPException(status_code=404, detail="Order not found")

    if "sandwich_id" in update_data:
        sandwich = db.query(models.Sandwich).filter(
            models.Sandwich.id == update_data["sandwich_id"]
        ).first()
        if sandwich is None:
            raise HTTPException(status_code=404, detail="Sandwich not found")

    db_order_detail = db.query(models.OrderDetail).filter(
        models.OrderDetail.id == order_detail_id
    )
    db_order_detail.update(update_data, synchronize_session=False)
    db.commit()
    return db_order_detail.first()


def delete(db: Session, order_detail_id: int):
    db_order_detail = db.query(models.OrderDetail).filter(
        models.OrderDetail.id == order_detail_id
    )
    db_order_detail.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)