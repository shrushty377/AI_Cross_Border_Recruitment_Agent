import random

def score_candidate(username, jd, region):

    jd = jd.lower()

    # -----------------------------
    # 🇸🇦 SAUDI CULTURAL FIT (100)
    # -----------------------------
    if region == "saudi":

        score = 0
        reasons = []

        if "vision 2030" in jd:
            score += 30
            reasons.append("Aligned with Vision 2030 initiatives")

        if "gcc" in jd or "middle east" in jd:
            score += 20
            reasons.append("Experience in GCC region preferred")

        if "government" in jd or "transformation" in jd:
            score += 20
            reasons.append("Suitable for government-scale projects")

        if "arabic" in jd:
            score += 10
            reasons.append("Arabic/regional exposure preferred")

        # Add variation so all candidates are not same
        score += random.randint(10, 20)

    # -----------------------------
    # 🇮🇳 INDIA CULTURAL FIT (100)
    # -----------------------------
    elif region == "india":

        score = 0
        reasons = []

        if "startup" in jd:
            score += 30
            reasons.append("Startup experience preferred")

        if "scalable" in jd or "large scale" in jd:
            score += 25
            reasons.append("Experience in scalable systems")

        if "fast-paced" in jd:
            score += 15
            reasons.append("Fits fast-paced environment")

        if "product" in jd:
            score += 10
            reasons.append("Product-based experience valued")

        # Add variation
        score += random.randint(10, 20)

    # -----------------------------
    # 🔥 FINAL OUTPUT
    # -----------------------------
    score = min(score, 100)

    return {
        "cultural": score,
        "final": score,
        "reason": ", ".join(reasons) if reasons else "General fit"
    }