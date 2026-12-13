from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import schemas.contact as contact_schema
import cruds.contact as contact_crud
from database import get_db
from datetime import datetime
router = APIRouter()

@router.get("/contacts",response_model=list[contact_schema.ContactList])
async def get_contact_all(db: AsyncSession = Depends(get_db)):
    return await contact_crud.get_contact_all(db)

@router.post("/contacts", response_model=contact_schema.ContactDetails)
async def create_contact(body: contact_schema.ContactCreate,db: AsyncSession = Depends(get_db)):
    return await contact_crud.create_contact(db,body)

@router.get("/contacts/{id}", response_model=contact_schema.ContactDetails)
async def get_contact(id: int, db: AsyncSession = Depends(get_db)):
    contact = await contact_crud.get_contact(db, id=id)
    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact

@router.put("/contacts/{id}", response_model=contact_schema.ContactDetails)
async def update_contact(id: int, body: contact_schema.ContactCreate, db: AsyncSession = Depends(get_db)):
    contact = await contact_crud.get_contact(db, id=id)
    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")
    return await contact_crud.update_contact(db, body=body, original=contact)

@router.delete("/contacts/{id}")
async def delete_contact(id: int, db: AsyncSession = Depends(get_db)):
    contact = await contact_crud.get_contact(db, id=id)
    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")
    return await contact_crud.delete_contact(db, original=contact)

def get_message():
    message = "hello, world"
    print(f"get_messageが実行された: {message}")
    return message

@router.get("/depends")
async def main(message: str = Depends(get_message)):
    print(f"エンドポイントにアクセスがあった: {message}")
    return {"message": message}







