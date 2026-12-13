from typing import List, Tuple
from sqlalchemy import select
from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession
import schemas.contact as contact_schema
import models.contact as contact_model
from datetime import datetime

async def create_contact(db: AsyncSession, contact: contact_schema.ContactCreate) -> contact_model.Contact:
    """
    DBに保存
    引数：
        db：DBセッション
        contact：作成するコンタクトのデータ
    戻り値：
        作成されたORMモデル
    """
    contact_data = contact.model_dump()
    if contact_data["url"] is not None:
        contact_data["url"] = str(contact_data["url"])

    db_contact = contact_model.Contact(**contact_data)

    db.add(db_contact) #追加
    await db.commit() #コミット（反映）
    await db.refresh(db_contact)
    return db_contact

async def get_contact_all(db: AsyncSession) -> List[Tuple[int, str, datetime]]:
    result: Result = await db.execute(
        select(
            contact_model.Contact.id,
            contact_model.Contact.name,
            contact_model.Contact.created_at
        )
    )
    return  result.all()

async def get_contact(db: AsyncSession, id: int) -> contact_model.Contact | None:
    query = select(contact_model.Contact).where(contact_model.Contact.id == id)
    result : Result = await db.execute(query)
    return result.scalars().first()

async def update_contact(
        db:AsyncSession,
        body: contact_schema.ContactCreate,
        original: contact_model.Contact
        ) -> contact_model.Contact:
    original.name = body.name
    original.email = body.email
    if body.url is not None:
        original.url = str(body.url)
    original.gender = body.gender
    original.message = body.message
    db.add(original) #追加
    await db.commit() #コミット（反映）
    await db.refresh(original)
    return original

async def delete_contact(
        db: AsyncSession,
        original: contact_model.Contact
        ) -> None:
    await db.delete(original)
    await db.commit()