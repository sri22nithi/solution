import json

# Load career data
with open("data.json") as f:
    career_data = json.load(f)

def generate_roadmap(skills, interests, goals):
    best_match = None
    max_score = 0

    for career in career_data:
        score = 0
        
        for skill in skills:
            if skill.lower() in [s.lower() for s in career["skills"]]:
                score += 2
        
        for interest in interests:
            if interest.lower() in career["domain"].lower():
                score += 1
        
        if score > max_score:
            max_score = score
            best_match = career

    if not best_match:
        return {"message": "No suitable career found"}

    return {
        "career": best_match["name"],
        "skills_to_learn": best_match["skills"],
        "courses": best_match["courses"],
        "timeline": best_match["timeline"]
    }