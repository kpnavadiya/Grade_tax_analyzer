# Grade & Tax Analyzer: Combine conditional logic for grades and tax eligibility;
# menu-driven program with grades and tax checks

def get_grade(mark):
    # return greade based on mark
    if mark >= 90:
        return 'A+'
    elif mark >=80:
        return 'A'
    elif mark >=70:
        return 'B'
    elif mark >=60:
        return 'C'
    elif mark >=50:
        return 'D'
    elif mark >=40:
        return 'E'
    else:
        return 'F'
    
def get_student_data():
    """Get student information and subject marks"""
    name = input("Enter student name: ").strip()
    num_subjects = int(input("Enter No. of Subjects:"))
    
    subjects = {}
    # store subject in Dictonary
    for i in range(num_subjects):
        subject = input(f"\nEnter subject {i+1} name: ").strip()
        mark = float(input(f"\nEnter mark for {subject}(out of 100): "))
        subjects[subject] = mark
    return subjects,num_subjects,name
    
def grades_analyzer(subjects,num_subjects):
    """Analyze grades and calculate statistics"""
    #print("Subjects: ",subjects)
    #print(type(subjects))
    grades = {subj: get_grade(mark) for subj, mark in subjects.items()}
    total = sum(subjects.values())
    avg = total / num_subjects
    overall_grade = get_grade(avg)
    highest_subject = max(subjects, key=subjects.get)
    lowest_subject = min(subjects, key=subjects.get)
    
    return grades,total,avg,overall_grade,highest_subject,lowest_subject

def print_result(student_data,subjects,num_subjects,name):
    """Display grade analysis results"""
    grades,total,avg,overall_grade,highest_subject,lowest_subject = student_data
    
    print("\n" + "=" * 50)
    print("RESULTS".center(50))
    print("=" * 50)
    
    print("\nIndividual Grades:")
    for subject, grade in grades.items():
        print(f"  {subject}: {subjects[subject]} → {grade}")
    
    print(f"\nTotal Marks: {total}")
    print(f"Average: {avg:.2f}")
    print(f"Overall Grade: {overall_grade}")
    print(f"\nHighest Subject: {highest_subject} ({subjects[highest_subject]})")
    print(f"Lowest Subject: {lowest_subject} ({subjects[lowest_subject]})")

def run_grade_analyzer():
    """Run the grade analyzer module"""
    print("\n" + "="*50)
    print("GRADE ANALYZER".center(50))
    print("=" * 50)
    subjects, num_subjects, name = get_student_data()
    #print(f"subjects: {subjects} Number of subject: {num_subjects}")
    # analyze grades
    student_data = grades_analyzer(subjects,num_subjects)
    #print(student_data)
    # print result
    print_result(student_data,subjects,num_subjects,name)

def get_tax_data():
    """Get tax-related information"""
    name = input("Enter name: ").strip()
    age = int(input("Enter age: "))
    annual_income = int(input("Enter Annual Income: "))
    
    return name, age, annual_income

def calculate_tax(age, income):
    """Calculate tax based on age and income"""
    
    if age < 18:
        return 0, "minors are not eligible for taxation"
        
    # Determine Tax slab
    if age < 60:
        exemption_limit = 250000
        category = " Individual (Below 60 years)"
    elif age < 80:
        exemption_limit = 300000
        category = " Senior Citizen (60-80 years)"
    else:
        exemption_limit = 500000
        category = " Super Senior Citizen (80+ years)"
        
    if income <= exemption_limit:
        return 0, f"Income below exemption limit for {category}"
        
    # calculate tax
    tax = 0 
    taxable_income = income - exemption_limit
    
    # Tax Slabs
    if taxable_income <= 250000:
        tax = taxable_income * 0.05
    elif taxable_income <= 500000:
        tax = 250000 * 0.05 + (taxable_income - 250000) * 0.10
    elif taxable_income <= 1000000:
        tax = 250000 * 0.05 + 250000 * 0.10 + (taxable_income - 500000) * 0.20
    else:
        tax = 250000 * 0.05 + 250000 * 0.10 + 500000 * 0.20 + (taxable_income - 1000000) * 0.30
    
    return tax, category

def print_tax_result(name, age, income, tax, category):
    """Display tax calculation results"""
    print("\n" + "=" * 60)
    print(f"TAX REPORT FOR: {name}".center(60))
    print("=" * 60)
    
    print(f"\n{'Name:':<30} {name}")
    print(f"{'Age:':<30} {age}")
    print(f"{'Category:':<30} {category}")
    print(f"{'Annual Income:':<30} ₹{income:,.2f}")
    print(f"{'Tax Payable:':<30} ₹{tax:,.2f}")
    
    if tax > 0:
        tax_percentage = (tax / income) * 100
        print(f"{'Effective Tax Rate:':<30} {tax_percentage:.2f}%")
        print(f"{'Net Income:':<30} ₹{income - tax:,.2f}")
    
    print("=" * 60)

def run_tax_calculator():
    """ Run the tax calculator"""
    print("\n" + "="*50)
    print("GRADE ANALYZER".center(50))
    print("=" * 50)
    
    # get data
    name, age, annual_income = get_tax_data()
    print(f"name: {name} age: {age} annual_income: {annual_income}")
    # calculate tax
    tax, category = calculate_tax(age, annual_income)
    # print result
    print_tax_result(name, age, annual_income, tax, category)   

def display_menu():
    """ Display main menu"""
    print("\n" + "+" + "-"*50 + "+")
    #width = 50
    #title = "Grade & Tax Analyzer App"
    print("|" + "GRADE & TAX ANALYZER".center(58) + "|")
    print("\n" + "+" + "-"*50 + "+")
    print("\n1. Grade Analyzer")
    print("2. Tax Calculator")
    print("3. Run Both Analyzers")
    print("4. Exit")
    print("\n" + "-" * 60)
    
    
def main():
    """ Main Program loop"""
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice(1-4): ").strip()
            
            if choice == '1':
                run_grade_analyzer()
            elif choice == '2':
                #print("run_tax_calculator")
                run_tax_calculator()
            elif choice == '3':
                # print("Both")
                run_grade_analyzer()
                print("\n" + "=" * 60)
                run_tax_calculator()
            elif choice == '4':
                print("\n" + "=" * 60)
                print("Thank you for using Grade & Tax Analyzer!".center(60))
                print("=" * 60)
                break
            else:
                print("\n Invalid choice! Please enter a number between(1-3)")
        except ValueError as e:
            print(f"\n Invalid input! {e}")
        except Exception as e:
            print(f"\n An Error occured: {e}")
    
    
if __name__ == "__main__":
    main()