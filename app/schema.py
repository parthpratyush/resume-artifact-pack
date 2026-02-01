def empty_artifact_pack():
    return {
        "student_profile": {
            "education": [
                {
                    "institution": "",
                    "degree": "",
                    "field": "",
                    "start_year": None,
                    "end_year": None,
                    "gpa": ""
                }
            ],
            "projects": [
                {
                    "name": "",
                    "highlights": []
                }
            ],
            "skills": {
                "languages": [],
                "frameworks": [],
                "tools": []
            },
            "constraints": {
                "locations_allowed": [],
                "visa_status": None,
                "earliest_start_date": None,
                "employment_types": []
            }
        },
        "bullet_bank": {},
        "answer_library": {
            "work_authorization": None,
            "availability": None,
            "relocation": None,
            "salary_expectations": None
        },
        "proof_pack": []
    }

