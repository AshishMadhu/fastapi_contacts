"""
Develop a simple contact form application with input fields for
Name, Email, and Message. The submitted data should be securely stored in a database.
"""
from pydantic import BaseModel

class ContactsBase(BaseModel):
    name: str
    email: str | None = None
    message: str | None = None

class ContactCreate(ContactsBase):
    pass

class ContactOut(ContactsBase):
    id: int
    name: str
    email: str | None = None
    message: str | None = None

    class Config:
        orm_mode = True
