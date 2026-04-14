from pydantic import BaseModel, Field
from typing import Optional

class LivreBase(BaseModel):
    titre: str = Field(..., json_schema_extra={"example": "L'Etranger"})
    auteur: str = Field(..., json_schema_extra={"example": "Albert Camus"})

class LivreCreate(LivreBase):
    pass

class LivreResponse(LivreBase):
    isbn: str
    disponible: bool
    
    class Config:
        from_attributes = True
