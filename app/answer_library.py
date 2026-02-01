# app/answer_library.py

def build_answer_library(constraints: dict) -> dict:
    """
    Reusable answers for common application questions.
    Facts only. If not provided, return None.
    """
    return {
        "work_authorization": constraints.get("visa_status"),
        "availability": constraints.get("earliest_start_date"),
        "relocation": (
            "Remote roles only"
            if "Remote" in constraints.get("locations_allowed", [])
            else None
        ),
        "salary_expectations": None
    }
