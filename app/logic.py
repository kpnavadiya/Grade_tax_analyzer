from typing import Tuple
from app.models.grade import GradeResult
from app.models.tax import TaxResult

def get_grade(mark: float) -> str:
    if mark >= 90:
        return 'A+'
    elif mark >= 80:
        return 'A'
    elif mark >= 70:
        return 'B'
    elif mark >= 60:
        return 'C'
    elif mark >= 50:
        return 'D'
    elif mark >= 40:
        return 'E'
    else:
        return 'F'

def analyze_grades(name: str, subjects: dict) -> GradeResult:
    grades = {subject: get_grade(mark) for subject, mark in subjects.items()}
    total = sum(subjects.values())
    count = len(subjects)
    average = total / count if count > 0 else 0
    overall = get_grade(average)
    highest = max(subjects, key=subjects.get)
    lowest = min(subjects, key=subjects.get)
    return GradeResult(
        name=name,
        grades=grades,
        total=total,
        average=average,
        overall_grade=overall,
        highest_subject=highest,
        lowest_subject=lowest
    )

def calculate_tax(age: int, income: int) -> Tuple[float, str]:
    if age < 18:
        return 0, "Minors are not eligible for taxation"

    if age < 60:
        exemption_limit = 250000
        category = "Individual (Below 60 years)"
    elif age < 80:
        exemption_limit = 300000
        category = "Senior Citizen (60-80 years)"
    else:
        exemption_limit = 500000
        category = "Super Senior Citizen (80+ years)"

    if income <= exemption_limit:
        return 0, f"Income below exemption limit for {category}"

    taxable_income = income - exemption_limit
    tax = 0

    if taxable_income <= 250000:
        tax = taxable_income * 0.05
    elif taxable_income <= 500000:
        tax = 250000 * 0.05 + (taxable_income - 250000) * 0.10
    elif taxable_income <= 1000000:
        tax = 250000 * 0.05 + 250000 * 0.10 + (taxable_income - 500000) * 0.20
    else:
        tax = 250000 * 0.05 + 250000 * 0.10 + 500000 * 0.20 + (taxable_income - 1000000) * 0.30

    return tax, category

def analyze_tax(name: str, age: int, income: int) -> TaxResult:
    tax, category = calculate_tax(age, income)
    effective_rate = (tax / income) * 100 if tax > 0 else None
    net_income = income - tax if tax > 0 else None
    return TaxResult(
        name=name,
        age=age,
        category=category,
        annual_income=income,
        tax_payable=tax,
        effective_tax_rate=effective_rate,
        net_income=net_income
    )
