\# AI Inclusive Credit Decision Engine



AI-assisted credit decisioning prototype designed to support underserved and thin-file borrowers using alternative documentation, borrower verification, and explainable underwriting logic.



\## Overview



Traditional credit models often rely heavily on bureau data and credit score, which can exclude borrowers with limited traditional credit history despite strong real-world payment behavior.



This prototype demonstrates a more inclusive workflow using:



\- alternative financial documentation

\- structured borrower verification

\- explainable scoring

\- human-in-the-loop underwriting support



The application is designed as \*\*AI-assisted decision support\*\*, not autonomous underwriting.



\---



\## Problem Statement



Many underserved borrowers are penalized by traditional underwriting models because they may not have:



\- deep bureau history

\- multiple trade lines

\- conventional credit profiles



However, they may still demonstrate financial reliability through:



\- paystubs or gig earnings statements

\- rent receipts

\- utility bills

\- phone bills

\- bank statements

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

│

├── app.py

├── test\_engine.py

├── requirements.txt

├── README.md

├── .gitignore

│

└── src/

&#x20;   ├── \_\_init\_\_.py

&#x20;   ├── models.py

&#x20;   ├── scoring.py

&#x20;   ├── decision\_engine.py

&#x20;   ├── extractor.py

&#x20;   └── sample\_cases.py

