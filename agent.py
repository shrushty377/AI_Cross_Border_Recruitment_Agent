from github_api import search_github_users
from scorer import score_candidate

def run_agent(jd):

    query = "python machine learning"

    # 🇸🇦 Riyadh
    riyadh_users = search_github_users(query, "Riyadh")
    riyadh_results = []

    for user in riyadh_users[:5]:
        score = score_candidate(user["username"], jd, "saudi")
        riyadh_results.append({**user, **score})

    # 🇮🇳 Hyderabad
    hyderabad_users = search_github_users(query, "Hyderabad")
    hyderabad_results = []

    for user in hyderabad_users[:5]:
        score = score_candidate(user["username"], jd, "india")
        hyderabad_results.append({**user, **score})

    return riyadh_results, hyderabad_results