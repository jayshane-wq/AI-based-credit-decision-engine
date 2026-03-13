## Live Demo

Try the application here:

App: https://ai-inclusive-credit-engine.streamlit.app


## AI Inclusive Credit Decision Engine

An AI-assisted credit decision prototype designed to support underserved and thin-file borrowers using alternative documentation, borrower verification, and explainable underwriting logic.

This project demonstrates how financial institutions could incorporate **non-traditional financial evidence** into underwriting decisions while keeping a **human-in-the-loop review process**.

---

## Overview

Traditional credit models often rely heavily on bureau data and credit score, which can exclude borrowers with limited traditional credit history despite strong real-world payment behavior.

This prototype demonstrates a more inclusive workflow using:

- alternative financial documentation
- structured borrower verification
- explainable scoring
- human-in-the-loop underwriting support

The application is designed as **AI-assisted decision support**, not autonomous underwriting.

---

## Problem Statement

Many underserved borrowers are penalized by traditional underwriting models because they may not have:

- deep bureau history
- multiple trade lines
- conventional credit profiles

However, they may still demonstrate financial reliability through:

- paystubs or gig earnings statements
- rent receipts
- utility bills
- phone bills
- bank statements

This application demonstrates how those signals can be incorporated into a **transparent underwriting decision engine**.

---

## Demo Workflow

1. Borrower uploads financial documents
2. AI extracts structured financial data
3. Borrower verifies extracted information
4. Underwriter reviews the verified profile
5. Decision engine produces an explainable recommendation

The goal is to combine **automation + human review** to improve fairness and regulatory comfort.

---

<<<<<<< HEAD
## Sample Documents

Example documents are included in the `sample_docs` folder to demonstrate the document extraction workflow.

Files included:

- sample_paystub.pdf
- sample_rent_receipt.pdf
- sample_utility_bill.pdf
- sample_phone_bill.pdf

Upload these in Step 1 of the Streamlit application to automatically populate borrower data fields.

This prototype explores how those signals can support a safer and more inclusive first-credit decision.



\---



\## Current Workflow



The application currently supports the following workflow:



1\. Borrower uploads available documents

2\. AI extracts values from supported structured PDFs

3\. Borrower verifies or edits extracted values

4\. Decision engine evaluates the borrower profile

5\. Underwriting-style output displays:

&#x20;  - decision

&#x20;  - recommended limit

&#x20;  - score breakdown

&#x20;  - reasons

&#x20;  - caution flags



This design keeps the borrower and eventual underwriter in the loop, which supports explainability and regulator comfort.



\---



\## Key Features



\- Streamlit user interface

\- Alternative-data credit decision engine

\- Affordability scoring

\- Stability scoring

\- Documentation confidence scoring

\- Document upload workflow

\- Basic PDF field extraction

\- Borrower verification step

\- Explainable underwriting output

\- Human-in-the-loop design



\---



\## Decision Logic



The prototype evaluates borrowers using three score categories:



\### 1. Affordability

Measures whether the borrower can reasonably support recurring obligations.



Examples:

\- monthly income

\- rent

\- utilities

\- other monthly debt



\### 2. Stability

Measures overall financial stability.



Examples:

\- employment duration

\- average bank balance

\- NSF / overdraft activity



\### 3. Documentation

Measures confidence in the borrower file.



Examples:

\- income proof provided

\- bank statements provided

\- rent receipt provided

\- utility bill provided

\- phone bill provided



The final score is calculated as a weighted combination of those categories and mapped to a decision tier.



\---



\## Example Decisions



The engine currently supports outcomes such as:



\- Approve

\- Approve Reduced Amount

\- Conditional Approve

\- Decline

\- Insufficient Documentation



\---



\## Project Structure



```text

ai-inclusive-credit-engine/

=======
## Application Architecture

```
Streamlit Interface
>>>>>>> f09538a (Add live Streamlit demo link)
│
├── Document Upload
│
├── Document Extraction
│   └── extractor.py
│
├── Borrower Model
│   └── models.py
│
├── Scoring Engine
│   └── scoring.py
│
└── Decision Engine
    └── decision_engine.py
```

The system produces:

- affordability score
- financial stability score
- documentation confidence score
- explainable credit recommendation

---

## Repository Structure

```
AI-Inclusive-Credit-Decision-Engine

app.py
requirements.txt
README.md
test_engine.py

src/
    models.py
    scoring.py
    decision_engine.py
    extractor.py
    sample_cases.py

sample_docs/
    sample_paystub.pdf
    sample_rent_receipt.pdf
    sample_utility_bill.pdf
    sample_phone_bill.pdf
```

---

## Running the Application

Install dependencies:

```
pip install -r requirements.txt
```

Run the Streamlit application:

```
streamlit run app.py
```

The application will open in your browser.

---

## Sample Documents

Example documents are included in the `sample_docs` folder to demonstrate the document extraction workflow.

Files included:

- sample_paystub.pdf
- sample_rent_receipt.pdf
- sample_utility_bill.pdf
- sample_phone_bill.pdf

Upload these in **Step 1 – Upload Documents** to test the extraction logic.

---

## Example Decision Output

The engine produces an explainable decision including:

- recommended credit limit
- final score
- score breakdown
- underwriting rationale
- caution flags

Example output:

```
Decision: Conditional Approval

Recommended Limit: $750
Final Score: 57.5

Score Breakdown:
Affordability: 50
Stability: 60
Documentation: 70

Reasons:
• Higher expense burden relative to income
• Moderate financial stability
• Good documentation coverage
```

---

## Important Note

This prototype is designed for **AI-assisted underwriting support**.

It is **not intended to replace regulated underwriting processes**, but rather to demonstrate how automation can assist underwriters by:

- structuring borrower documentation
- highlighting financial patterns
- providing explainable scoring

Human review remains a critical part of the workflow.

---

## Future Enhancements

Potential next steps include:

- OCR integration (Tesseract) for scanned documents
- ML-based income classification
- risk modeling improvements
- fraud detection signals
- borrower document confidence scoring
- API deployment for scalable underwriting services

---

## Author

Jason Shane

AI / Operations / Financial Services Leader exploring how AI-driven automation can improve financial access and operational efficiency in regulated industries.

GitHub  
https://github.com/jayshane-wq