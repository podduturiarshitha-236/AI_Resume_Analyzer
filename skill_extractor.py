def extract_skills(text):

    skills = [
        "python",
        "java",
        "c",
        "c++",
        "sql",
        "html",
        "css",
        "javascript",
        "react",
        "node.js",
        "mongodb",
        "mysql",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "tensorflow",
        "keras",
        "pandas",
        "numpy",
        "opencv",
        "docker",
        "git",
        "github",
        "flask",
        "fastapi",
        "excel",
        "power bi"
    ]

    found_skills = []

    for skill in skills:
        if skill in text:
            found_skills.append(skill)

    return found_skills