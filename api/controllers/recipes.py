from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from ..models import models


def create(db: Session, recipe):
    sandwich = db.query(models.Sandwich).filter(models.Sandwich.id == recipe.sandwich_id).first()
    resource = db.query(models.Resource).filter(models.Resource.id == recipe.resource_id).first()

    if sandwich is None:
        raise HTTPException(status_code=404, detail="Sandwich not found")
    if resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")

    db_recipe = models.Recipe(
        sandwich_id=recipe.sandwich_id,
        resource_id=recipe.resource_id,
        amount=recipe.amount
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


def read_all(db: Session):
    return db.query(models.Recipe).all()


def read_one(db: Session, recipe_id: int):
    return db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()


def update(db: Session, recipe_id: int, recipe):
    update_data = recipe.model_dump(exclude_unset=True)

    if "sandwich_id" in update_data:
        sandwich = db.query(models.Sandwich).filter(
            models.Sandwich.id == update_data["sandwich_id"]
        ).first()
        if sandwich is None:
            raise HTTPException(status_code=404, detail="Sandwich not found")

    if "resource_id" in update_data:
        resource = db.query(models.Resource).filter(
            models.Resource.id == update_data["resource_id"]
        ).first()
        if resource is None:
            raise HTTPException(status_code=404, detail="Resource not found")

    db_recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    db_recipe.update(update_data, synchronize_session=False)
    db.commit()
    return db_recipe.first()


def delete(db: Session, recipe_id: int):
    db_recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    db_recipe.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)