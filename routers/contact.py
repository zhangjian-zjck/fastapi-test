from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
import schemas.contact as contact_schema
import cruds.contact as contact_crud
from database import get_db
from datetime import datetime
router = APIRouter()

@router.get("/contacts",response_model=list[contact_schema.ContactList])
async def get_contact_all():
    dummy_date = datetime.now()
    return[contact_schema.Contact(
        id=1,
        name="山田",
        email="test@test.com",
        url="http://test.com",
        gender=1, message="テスト",
        is_enable=False,
        created_at=dummy_date
    )]

@router.post("/contacts", response_model=contact_schema.ContactDetails)
async def create_contact(body: contact_schema.ContactCreate,db: AsyncSession = Depends(get_db)):
    return await contact_crud.create_contact(db,body)

@router.get("/contacts/{id}", response_model=contact_schema.ContactDetails)
async def get_contact(id: int):
    return contact_schema.Contact(id)

@router.put("/contacts/{id}", response_model=contact_schema.ContactDetails)
async def update_contact(id: int, body: contact_schema.ContactCreate):
    return contact_schema.Contact(**body.model_dump())

@router.delete("/contacts/{id}", response_model=contact_schema.ContactDetails)
async def delete_contact(id: int):
    return


