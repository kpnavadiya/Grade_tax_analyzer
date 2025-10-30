from pydantic import BaseModel, conint
from typing import Optional

class TaxRequest(BaseModel):
    name: str
    age: conint(ge=0)
    annual_income: conint(ge=0)

class TaxResult(BaseModel):
    name: str
    age: int
    category: str
    annual_income: float
    tax_payable: float
    effective_tax_rate: Optional[float] = None
    net_income: Optional[float] = None


