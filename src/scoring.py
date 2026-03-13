def affordability_score(applicant):
    """
    Measures whether the applicant can reasonably support recurring expenses.
    """
    if applicant.monthly_income <= 0:
        return 0

    total_expenses = applicant.rent + applicant.utilities + applicant.other_debt
    expense_ratio = total_expenses / applicant.monthly_income

    score = 100

    if expense_ratio > 0.70:
        score -= 50
    elif expense_ratio > 0.50:
        score -= 30
    elif expense_ratio > 0.40:
        score -= 15

    return max(score, 0)


def stability_score(applicant):
    """
    Measures financial stability using employment length, bank cushion,
    and NSF/overdraft behavior.
    """
    score = 50

    if applicant.employment_months > 24:
        score += 20
    elif applicant.employment_months > 12:
        score += 10

    if applicant.avg_bank_balance > 2000:
        score += 20
    elif applicant.avg_bank_balance > 500:
        score += 10

    score -= applicant.nsf_count * 10

    return max(min(score, 100), 0)


def documentation_score(applicant):
    """
    Measures documentation confidence.
    Income proof is mandatory for a decisionable application.
    """
    if not applicant.income_proof:
        return 0

    score = 40

    if applicant.bank_statements:
        score += 30

    if applicant.rent_receipt:
        score += 15

    if applicant.utility_bill:
        score += 10

    if applicant.phone_bill:
        score += 5

    return min(score, 100)