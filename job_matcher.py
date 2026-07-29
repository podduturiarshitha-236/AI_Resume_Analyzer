import pandas as pd

def match_jobs(user_skills):

    jobs = pd.read_csv("data/job_roles.csv")

    results = []

    for index, row in jobs.iterrows():

        job = row["Job Role"]

        required_skills = row["Skills"].split(",")

        required_skills = [skill.strip().lower() for skill in required_skills]

        matched = len(set(user_skills) & set(required_skills))

        score = (matched / len(required_skills)) * 100

        results.append({
            "Job Role": job,
            "Score": round(score, 2)
        })

    results = sorted(results, key=lambda x: x["Score"], reverse=True)

    return results