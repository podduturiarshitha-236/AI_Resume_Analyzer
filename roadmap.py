def find_missing_skills(user_skills, required_skills):

    missing = []

    for skill in required_skills:
        if skill.lower() not in user_skills:
            missing.append(skill)

    return missing

def generate_roadmap(missing_skills):

    roadmap = []

    week = 1

    for skill in missing_skills:
        roadmap.append(f"Week {week}: Learn {skill.title()}")
        week += 1

    return roadmap