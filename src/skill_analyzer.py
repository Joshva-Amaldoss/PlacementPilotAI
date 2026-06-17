from .ai_engine import ai_engine

class SkillAnalyzer:
    def analyze(self, profile):
        if ai_engine.is_online:
            return self._analyze_online(profile)
        else:
            return self._analyze_offline(profile)

    def _analyze_offline(self, profile):
        skills = profile.get('skills', [])
        target_role = profile.get('target_role', '').lower()
        cgpa = profile.get('cgpa', 0)
        
        # Simple rule-based calculation
        readiness_score = min(100, (len(skills) * 10) + (float(cgpa) * 5))
        
        strengths = [s for s in skills if len(s) > 3]
        weaknesses = ["Limited project experience" if len(skills) < 3 else "Needs deeper technical mastery"]
        
        # Skill Gaps based on common roles
        gaps = []
        if 'developer' in target_role:
            if 'dsa' not in [s.lower() for s in skills]: gaps.append('Data Structures & Algorithms')
            if 'git' not in [s.lower() for s in skills]: gaps.append('Version Control (Git)')
        
        return {
            "readiness_score": readiness_score,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "skill_gaps": gaps,
            "summary": f"Candidate is a {profile.get('current_year')} student pursuing {profile.get('degree')}. Readiness is currently at {readiness_score}%."
        }

    def _analyze_online(self, profile):
        prompt = f"""
        Analyze the following student profile for placement readiness:
        Name: {profile.get('name')}
        Degree: {profile.get('degree')}
        Department: {profile.get('department')}
        Year: {profile.get('current_year')}
        CGPA: {profile.get('cgpa')}
        Skills: {', '.join(profile.get('skills', []))}
        Target Role: {profile.get('target_role')}
        
        Provide a JSON response with:
        - readiness_score (0-100)
        - strengths (list)
        - weaknesses (list)
        - skill_gaps (list)
        - summary (string)
        """
        import json
        response = ai_engine.get_completion(prompt, system_prompt="You are an expert career counselor. Return ONLY JSON.")
        try:
            return json.loads(response)
        except:
            return self._analyze_offline(profile)

skill_analyzer = SkillAnalyzer()
