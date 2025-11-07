from fastapi import FastAPI, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Account, Operation

# Cria tabelas (caso não existam)
Base.metadata.create_all(bind=engine)

app = FastAPI()

# DELETE /accounts/{id}
@app.delete("/accounts/{account_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_account(account_id: int, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    db.delete(account)  # Cascade delete remove também as operações
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)