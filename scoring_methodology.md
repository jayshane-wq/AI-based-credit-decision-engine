# Credit Scoring Methodology

This prototype evaluates borrower eligibility using three scoring dimensions.

## 1. Affordability Score

Measures ability to repay based on income relative to monthly obligations.

Inputs:
- income
- rent
- utilities
- phone bill

Formula:

expense_ratio = total_expenses / income

Scoring logic:

expense_ratio < 0.30 → strong affordability  
expense_ratio < 0.50 → moderate affordability  
expense_ratio > 0.50 → high burden

---

## 2. Stability Score

Measures consistency of financial signals.

Signals considered:

- income stability
- expense regularity
- verified documentation

Higher stability increases score.

---

## 3. Documentation Confidence

Measures strength of financial evidence.

Signals include:

- verified paystub
- rent payment proof
- utility payment history
- phone payment history

More verified documents increase confidence score.

---

## Final Score

Final score = weighted combination of:

Affordability  
Stability  
Documentation

The final decision engine produces:

• Approved  
• Conditional Approval  
• Decline

with an explainable rationale.