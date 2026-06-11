def extract_skills(jd):
    common_skills = [
        "python", "machine learning", "nlp", "sql",
        "deep learning", "data science", "api"
    ]
    
    jd_lower = jd.lower()
    return [skill for skill in common_skills if skill in jd_lower]


def extract_cultural_requirements(jd):
    jd_lower = jd.lower()

    saudi_keywords = [
        "vision 2030", "gcc", "middle east",
        "saudi", "government", "enterprise"
    ]

    india_keywords = [
        "startup", "fast-paced", "scalable",
        "microservices", "product", "high growth"
    ]

    return {
        "saudi": [kw for kw in saudi_keywords if kw in jd_lower],
        "india": [kw for kw in india_keywords if kw in jd_lower]
    }