import re

def analyze_resume(resume_text, job_skills):
    # Text ko lowercase karke saaf lafzon mein torein
    clean_words = set(re.findall(r"[a-z0-9\+\#\.]+", resume_text.lower()))
    
    matched = []
    missing = []
    
    for skill in job_skills:
        if skill.lower() in clean_words:
            matched.append(skill)
        else:
            missing.append(skill)
            
    score = round((len(matched) / len(job_skills)) * 100, 1) if job_skills else 0
    return {
        "match_score": f"{score}%",
        "matched_skills": matched,
        "missing_skills": missing
    }

if __name__ == "__main__":
    sample_resume = "Data Analyst skilled in Python, SQL, Excel, Tableau, and GitHub."
    required_skills = ["Python", "SQL", "Tableau", "PowerBI", "Docker"]
    
    result = analyze_resume(sample_resume, required_skills)
    print("ATS Match Score:", result["match_score"])
    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
