from pydantic import BaseModel, confloat
from typing import Dict

class StudentGradeRequest(BaseModel):
    name: str
    subjects: Dict[str, confloat(ge=0, le=100)]

class GradeResult(BaseModel):
    name: str
    grades: Dict[str, str]
    total: float
    average: float
    overall_grade: str
    highest_subject: str
    lowest_subject: str
