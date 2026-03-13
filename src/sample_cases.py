from src.models import Applicant


sample_applicants = [
    Applicant(
        name="Thin File Renter",
        monthly_income=4200,
        rent=1200,
        utilities=200,
        other_debt=300,
        avg_bank_balance=900,
        nsf_count=1,
        employment_months=18,
        income_proof=True,
        bank_statements=True,
        rent_receipt=True,
        utility_bill=True,
        phone_bill=False
    ),
    Applicant(
        name="Gig Worker",
        monthly_income=3800,
        rent=1100,
        utilities=180,
        other_debt=150,
        avg_bank_balance=700,
        nsf_count=2,
        employment_months=10,
        income_proof=True,
        bank_statements=True,
        rent_receipt=False,
        utility_bill=True,
        phone_bill=True
    ),
    Applicant(
        name="Overburdened Borrower",
        monthly_income=3000,
        rent=1400,
        utilities=250,
        other_debt=700,
        avg_bank_balance=250,
        nsf_count=3,
        employment_months=8,
        income_proof=True,
        bank_statements=True,
        rent_receipt=True,
        utility_bill=False,
        phone_bill=False
    ),
    Applicant(
        name="Strong Alternative Data Borrower",
        monthly_income=5000,
        rent=1300,
        utilities=220,
        other_debt=250,
        avg_bank_balance=2500,
        nsf_count=0,
        employment_months=30,
        income_proof=True,
        bank_statements=True,
        rent_receipt=True,
        utility_bill=True,
        phone_bill=True
    )
]