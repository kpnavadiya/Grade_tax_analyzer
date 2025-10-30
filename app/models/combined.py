from pydantic import BaseModel
from .grade import StudentGradeRequest
from .tax import TaxRequest

class CombinedRequest(BaseModel):
    grade_data: StudentGradeRequest
    tax_data: TaxRequest
