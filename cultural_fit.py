def cultural_score(candidate, jd_culture, region):
    score = 0
    text = (candidate["bio"] + " " + " ".join(candidate["repos"])).lower()

    reasons = []

    if region == "riyadh":
        for kw in jd_culture["saudi"]:
            if kw in text:
                score += 10
                reasons.append(f"Matches {kw}")

    elif region == "hyderabad":
        for kw in jd_culture["india"]:
            if kw in text:
                score += 10
                reasons.append(f"Matches {kw}")

    return min(score, 30), reasons