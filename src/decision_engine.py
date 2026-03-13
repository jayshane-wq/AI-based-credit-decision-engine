from src.scoring import affordability_score, stability_score, documentation_score


def evaluate_applicant(applicant):

    aff = affordability_score(applicant)
    stab = stability_score(applicant)
    doc = documentation_score(applicant)

    caution_flags = []
    reasons = []

    if not applicant.income_proof:
        return {
            "affordability_score": aff,
            "stability_score": stab,
            "documentation_score": doc,
            "final_score": 0,
            "decision": "Insufficient Documentation",
            "recommended_limit": 0,
            "reasons": ["Income proof is required for decisioning."],
            "caution_flags": ["Missing income verification"]
        }

    if applicant.nsf_count >= 2:
        caution_flags.append("Multiple NSF/overdraft events")

    if applicant.employment_months < 12:
        caution_flags.append("Short employment history")

    if applicant.avg_bank_balance < 300:
        caution_flags.append("Low average bank balance")

    if doc < 70:
        caution_flags.append("Limited documentation coverage")

    final_score = (aff * 0.45) + (stab * 0.35) + (doc * 0.20)

    if aff >= 85:
        reasons.append("Strong affordability profile.")
    elif aff >= 70:
        reasons.append("Manageable recurring expense burden.")
    else:
        reasons.append("Higher expense burden relative to income.")

    if stab >= 80:
        reasons.append("Strong financial stability indicators.")
    elif stab >= 60:
        reasons.append("Moderate financial stability.")
    else:
        reasons.append("Limited stability indicators.")

    if doc >= 85:
        reasons.append("Full documentation provided.")
    elif doc >= 65:
        reasons.append("Good documentation coverage.")
    else:
        reasons.append("Partial documentation coverage.")

    if aff < 40:
        decision = "Decline"
        recommended_limit = 0
        reasons.append("Affordability too weak for safe lending.")
    elif final_score >= 80:
        decision = "Approve"
        recommended_limit = 2500
    elif final_score >= 65:
        decision = "Approve Reduced Amount"
        recommended_limit = 1500
    elif final_score >= 55:
        decision = "Conditional Approve"
        recommended_limit = 750
        reasons.append("Smaller starter credit recommended.")
    else:
        decision = "Decline"
        recommended_limit = 0

    return {
        "affordability_score": aff,
        "stability_score": stab,
        "documentation_score": doc,
        "final_score": round(final_score, 2),
        "decision": decision,
        "recommended_limit": recommended_limit,
        "reasons": reasons,
        "caution_flags": caution_flags
    }