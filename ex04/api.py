from fastapi import FastAPI, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Account, Operation
from schemas import OperationCreate, OperationSchema

Base.metadata.create_all(bind=engine)

app = FastAPI()  # <-- ESSA LINHA É ESSENCIAL

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/accounts/{account_id}/operations", response_model=OperationSchema, status_code=status.HTTP_201_CREATED)
def create_operation(account_id: int, operation_data: OperationCreate, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    new_op = Operation(
        account_id=account_id,
        operation=operation_data.operation,
        amount=operation_data.amount
    )
    db.add(new_op)
    db.commit()
    db.refresh(new_op)
    return new_op


@app.get("/accounts/{account_id}/operations", response_model=list[OperationSchema])
def get_operations(account_id: int, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    operations = db.query(Operation).filter(Operation.account_id == account_id).all()
    if not operations:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    return operations
