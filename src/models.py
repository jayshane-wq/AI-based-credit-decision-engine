from dataclasses import dataclass

@dataclass
class Applicant:
    name: str
    monthly_income: float
    rent: float
    utilities: float
    other_debt: float
    avg_bank_balance: float
    nsf_count: int
    employment_months: int

    # document flags
    income_proof: bool
    bank_statements: bool
    rent_receipt: bool
    utility_bill: bool
    phone_bill: bool