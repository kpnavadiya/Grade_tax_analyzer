from fastapi import APIRouter, HTTPException
from app.models.grade import StudentGradeRequest, GradeResult
from app.models.tax import TaxRequest, TaxResult
from app.models.combined import CombinedRequest
from app.logic import analyze_grades, analyze_tax

router = APIRouter()

@router.post("/grade", response_model=GradeResult)
def grade_endpoint(data: StudentGradeRequest):
    if not data.subjects:
        raise HTTPException(status_code=400, detail="Subjects cannot be empty")
    return analyze_grades(data.name, data.subjects)

@router.post("/tax", response_model=TaxResult)
def tax_endpoint(data: TaxRequest):
    return analyze_tax(data.name, data.age, data.annual_income)

@router.post("/analyze")
def combined_endpoint(data: CombinedRequest):
    grade_result = analyze_grades(data.grade_data.name, data.grade_data.subjects)
    tax_result = analyze_tax(data.tax_data.name, data.tax_data.age, data.tax_data.annual_income)
    return {"grade_result": grade_result, "tax_result": tax_result}
