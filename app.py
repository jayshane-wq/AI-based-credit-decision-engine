import streamlit as st

from src.models import Applicant
from src.decision_engine import evaluate_applicant
from src.extractor import (
    extract_text_from_pdf,
    extract_income_from_paystub,
    extract_rent_amount,
    extract_utility_amount,
    extract_phone_amount
)

st.set_page_config(page_title="AI Inclusive Credit Engine", layout="centered")

st.title("AI Inclusive Credit Decision Engine")
st.write("Upload borrower documents or manually enter borrower information.")

st.divider()

st.header("Step 1 — Upload Documents")

paystub = st.file_uploader("Upload Paystub / Income Proof", type=["pdf", "png", "jpg"])
bank_statement = st.file_uploader("Upload Bank Statement", type=["pdf"])
rent_receipt = st.file_uploader("Upload Rent Receipt", type=["pdf", "png", "jpg"])
utility_bill = st.file_uploader("Upload Utility Bill", type=["pdf", "png", "jpg"])
phone_bill = st.file_uploader("Upload Phone Bill", type=["pdf", "png", "jpg"])

# Default extracted values
extracted_income = None
extracted_rent = None
extracted_utility = None
extracted_phone = None

# Extract from uploaded PDFs
if paystub is not None and paystub.name.lower().endswith(".pdf"):
    paystub_text = extract_text_from_pdf(paystub)
    extracted_income = extract_income_from_paystub(paystub_text)

if rent_receipt is not None and rent_receipt.name.lower().endswith(".pdf"):
    rent_text = extract_text_from_pdf(rent_receipt)
    extracted_rent = extract_rent_amount(rent_text)

if utility_bill is not None and utility_bill.name.lower().endswith(".pdf"):
    utility_text = extract_text_from_pdf(utility_bill)
    extracted_utility = extract_utility_amount(utility_text)

if phone_bill is not None and phone_bill.name.lower().endswith(".pdf"):
    phone_text = extract_text_from_pdf(phone_bill)
    extracted_phone = extract_phone_amount(phone_text)

st.divider()

st.subheader("AI Extracted Values")

extract_col1, extract_col2 = st.columns(2)

with extract_col1:
    st.write("**Detected Monthly Income:**", extracted_income if extracted_income is not None else "Not detected")
    st.write("**Detected Rent:**", extracted_rent if extracted_rent is not None else "Not detected")

with extract_col2:
    st.write("**Detected Utility Amount:**", extracted_utility if extracted_utility is not None else "Not detected")
    st.write("**Detected Phone Amount:**", extracted_phone if extracted_phone is not None else "Not detected")

st.divider()

st.header("Step 2 — Borrower Profile (Verify or Edit)")

name = st.text_input("Applicant Name", value="Jason Smith")

monthly_income = st.number_input(
    "Monthly Income",
    min_value=0.0,
    value=float(extracted_income) if extracted_income is not None else 4200.0,
    step=100.0
)

rent = st.number_input(
    "Monthly Rent",
    min_value=0.0,
    value=float(extracted_rent) if extracted_rent is not None else 1200.0,
    step=50.0
)

utilities = st.number_input(
    "Monthly Utilities",
    min_value=0.0,
    value=float(extracted_utility) if extracted_utility is not None else 200.0,
    step=25.0
)

other_debt = st.number_input("Other Monthly Debt", min_value=0.0, value=300.0, step=50.0)
avg_bank_balance = st.number_input("Average Bank Balance", min_value=0.0, value=900.0, step=50.0)
nsf_count = st.number_input("NSF / Overdraft Count", min_value=0, value=1, step=1)
employment_months = st.number_input("Employment Months", min_value=0, value=18, step=1)

st.divider()

st.header("Step 3 — Documentation Status")

income_proof = paystub is not None
bank_statements = bank_statement is not None
rent_doc = rent_receipt is not None
utility_doc = utility_bill is not None
phone_doc = phone_bill is not None

st.write("Detected Documentation:")
st.write("Income Proof:", income_proof)
st.write("Bank Statements:", bank_statements)
st.write("Rent Receipt:", rent_doc)
st.write("Utility Bill:", utility_doc)
st.write("Phone Bill:", phone_doc)

st.divider()

if st.button("Evaluate Borrower"):
    applicant = Applicant(
        name=name,
        monthly_income=monthly_income,
        rent=rent,
        utilities=utilities,
        other_debt=other_debt,
        avg_bank_balance=avg_bank_balance,
        nsf_count=nsf_count,
        employment_months=employment_months,
        income_proof=income_proof,
        bank_statements=bank_statements,
        rent_receipt=rent_doc,
        utility_bill=utility_doc,
        phone_bill=phone_doc
    )

    result = evaluate_applicant(applicant)

    st.divider()
    st.header("Decision Result")

    decision = result["decision"]

    if decision == "Approve":
        st.success(f"Decision: {decision}")
    elif decision in ["Approve Reduced Amount", "Conditional Approve"]:
        st.warning(f"Decision: {decision}")
    else:
        st.error(f"Decision: {decision}")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Recommended Limit", f"${result['recommended_limit']:,}")

    with col2:
        st.metric("Final Score", result["final_score"])

    with col3:
        st.metric("Applicant", applicant.name)

    st.subheader("Score Breakdown")

    score_col1, score_col2, score_col3 = st.columns(3)

    with score_col1:
        st.metric("Affordability", result["affordability_score"])

    with score_col2:
        st.metric("Stability", result["stability_score"])

    with score_col3:
        st.metric("Documentation", result["documentation_score"])

    st.subheader("Reasons")
    for reason in result["reasons"]:
        st.write(f"- {reason}")

    st.subheader("Caution Flags")
    if result["caution_flags"]:
        for flag in result["caution_flags"]:
            st.write(f"- {flag}")
    else:
        st.write("No caution flags identified.")

    st.info(
        "Prototype only: This workflow is designed as AI-assisted, human-reviewed "
        "decision support and is not intended to replace regulated underwriting controls."
    )