import pandas as pd

def calculated_score(user, scheme):
    score = 0
    reasons = []

    #age match
    if scheme["Min Age"]<= user.age <=scheme["Max Age"]:
        score += 40
        reasons.append("Age eligible")

    #gender match
    if scheme["Gender Focus"] == "All" or scheme ["Gender Focus"].lower() == user.gender.lower():
        score += 30
        reasons.append("Gender Eligible")

    #category match
    if user.category.lower() in scheme["Target Group"].lower():
        score += 30
        reasons.append("Category match")

    return score, reasons

def recommend_schemes(user,df):
    result = []

    for _, scheme in df.iterrows():
        score, reasons = calculated_score(user, scheme)
        if score > 0:
            scheme_dict = scheme.to_dict()
            scheme_dict["eligibilty_score"] = score
            scheme_dict["why recommend"] = ",".join(reasons)
            result.append(scheme_dict)

    #sorting by highest score
    results = sorted(result, key = lambda x:x["eligibilty_score"],reverse=True)
    return results[:5]
