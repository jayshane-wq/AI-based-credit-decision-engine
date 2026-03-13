from src.decision_engine import evaluate_applicant
from src.sample_cases import sample_applicants

print("RUNNING SAMPLE CREDIT DECISIONS\n")

for applicant in sample_applicants:
    result = evaluate_applicant(applicant)

    print("=" * 50)
    print(f"Applicant: {applicant.name}")
    print(f"Decision: {result['decision']}")
    print(f"Recommended Limit: ${result['recommended_limit']}")
    print(f"Affordability Score: {result['affordability_score']}")
    print(f"Stability Score: {result['stability_score']}")
    print(f"Documentation Score: {result['documentation_score']}")
    print(f"Final Score: {result['final_score']}")
    print("Reasons:")
    
    for reason in result["reasons"]:
        print(f" - {reason}")

    print()