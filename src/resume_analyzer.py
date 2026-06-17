import re
from .ai_engine import ai_engine

class ResumeAnalyzer:
    def analyze(self, resume_text, target_role="Software Engineer"):
        if ai_engine.is_online:
            return self._analyze_online(resume_text, target_role)
        else:
            return self._analyze_offline(resume_text, target_role)

    def _analyze_offline(self, resume_text, target_role):
        keywords = ["python", "java", "sql", "git", "project", "led", "developed", "optimization", "team"]
        found_keywords = [k for k in keywords if re.search(r'\b' + k + r'\b', resume_text.lower())]
        
        ats_score = min(100, (len(found_keywords) / len(keywords)) * 100)
        missing_skills = [k for k in keywords if k not in found_keywords]
        
        return {
            "ats_score": round(ats_score),
            "missing_skills": missing_skills,
            "missing_keywords": missing_skills,
            "weak_sections": ["Experience" if len(resume_text) < 500 else "Skills"],
            "suggestions": ["Include more quantifiable achievements.", "Tailor keywords to the job description."]
        }

    def _analyze_online(self, resume_text, target_role):
        prompt = f"""
        Analyze the following resume for a {target_role} position:
        Resume Text: {resume_text[:2000]}
        
        Provide a JSON response with:
        - ats_score (0-100)
        - missing_skills (list)
        - missing_keywords (list)
        - weak_sections (list)
        - suggestions (list)
        """
        import json
        response = ai_engine.get_completion(prompt, system_prompt="You are an ATS resume expert. Return ONLY JSON.")
        try:
            return json.loads(response)
        except:
            return self._analyze_offline(resume_text, target_role)

resume_analyzer = ResumeAnalyzer()
