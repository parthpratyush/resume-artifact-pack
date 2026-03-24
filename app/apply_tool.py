def apply_to_job(job, application_text):
    print("\n🚀 APPLYING TO JOB...\n")

    print(f"Job: {job}")
    print("\nApplication Submitted:\n")
    print(application_text)

    return {
        "status": "success",
        "job": job
    }