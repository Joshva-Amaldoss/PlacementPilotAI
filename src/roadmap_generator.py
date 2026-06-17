from .ai_engine import ai_engine

class RoadmapGenerator:
    def generate(self, profile):
        if ai_engine.is_online:
            return self._generate_online(profile)
        else:
            return self._generate_offline(profile)

    def _generate_offline(self, profile):
        role = profile.get('target_role', 'Software Engineer')
        return {
            "30_day": ["Master basic syntax of core language", "Solve 50 easy LeetCode problems", "Create a basic GitHub profile"],
            "60_day": ["Build a small project using a framework", "Study OS, DBMS, and Networking fundamentals", "Practice intermediate DSA types"],
            "90_day": ["Complete 2 major projects", "Perform 5 mock HR interviews", "Optimize resume and start applying"]
        }

    def _generate_online(self, profile):
        prompt = f"""
        Generate a 30-60-90 day placement preparation roadmap for:
        Target Role: {profile.get('target_role')}
        Current Skills: {', '.join(profile.get('skills', []))}
        
        Provide a JSON response with keys '30_day', '60_day', '90_day', each containing a list of tasks.
        """
        import json
        response = ai_engine.get_completion(prompt, system_prompt="You are a career roadmap specialist. Return ONLY JSON.")
        try:
            return json.loads(response)
        except:
            return self._generate_offline(profile)

roadmap_generator = RoadmapGenerator()
