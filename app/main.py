import os
from decimal import Decimal
from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from .database import engine as default_engine, build_engine
from .models import Base, Account  # , Movement  (sin endpoints de movimientos todavía)
from .schemas import AccountCreate, AccountRead, AccountUpdate  # , MovementCreate, MovementRead

VERSION =  "1.0.0"

#comentario1 

def create_app(db_engine=None) -> FastAPI:
    db_engine = db_engine or default_engine
    Base.metadata.create_all(bind=db_engine)
    SessionFactory = sessionmaker(autocommit=False, autoflush=False, bind=db_engine)
    
    def get_db():
        db = SessionFactory()
        try:
            yield db
        finally:
            db.close()

    app = FastAPI(
        title="API de cuentas bancarias",
        description="API REST didáctica para gestionar cuentas y sus movimientos usando SQLite.",
        version=VERSION,
    )

    @app.get("/health", tags=["health"])
    def health():
        return {"status": "ok"}

    @app.post("/accounts", response_model=AccountRead, status_code=status.HTTP_201_CREATED, tags=["accounts"])
    def create_account(payload: AccountCreate, db: Session = Depends(get_db)):
        account = Account(
            owner=payload.owner.strip(),
            account_number=payload.account_number.strip(),
            currency=payload.currency,
            balance=payload.initial_balance,
        )
        db.add(account)
        try:
            db.commit()
            db.refresh(account)
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="El número de cuenta ya existe")
        return account

    @app.get("/accounts", response_model=list[AccountRead], tags=["accounts"])
    def list_accounts(
        skip: int = Query(default=0, ge=0),
        limit: int = Query(default=100, ge=1, le=500),
        db: Session = Depends(get_db),
    ):
        return db.scalars(select(Account).offset(skip).limit(limit).order_by(Account.id)).all()

    @app.get("/accounts/{account_id}", response_model=AccountRead, tags=["accounts"])
    def get_account(account_id: int, db: Session = Depends(get_db)):
        account = db.get(Account, account_id)
        if account is None:
            raise HTTPException(status_code=404, detail="Cuenta no encontrada")
        return account

    @app.patch("/accounts/{account_id}", response_model=AccountRead, tags=["accounts"])
    def update_account(account_id: int, payload: AccountUpdate, db: Session = Depends(get_db)):
        account = db.get(Account, account_id)
        if account is None:
            raise HTTPException(status_code=404, detail="Cuenta no encontrada")
        for field, value in payload.model_dump(exclude_unset=True).items():
            if value is not None:
                setattr(account, field, value.strip())
        db.commit()
        db.refresh(account)
        return account

    @app.delete("/accounts/{account_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["accounts"])
    def delete_account(account_id: int, db: Session = Depends(get_db)):
        account = db.get(Account, account_id)
        if account is None:
            raise HTTPException(status_code=404, detail="Cuenta no encontrada")
        db.delete(account)
        db.commit()
        return None

    return app

app = create_app()
