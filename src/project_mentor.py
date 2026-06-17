from .ai_engine import ai_engine

class ProjectMentor:
    def recommend(self, skills, target_role):
        if ai_engine.is_online:
            return self._recommend_online(skills, target_role)
        else:
            return self._recommend_offline(skills, target_role)

    def _recommend_offline(self, skills, target_role):
        return [
            {
                "title": "Task Manager App",
                "description": "A CRUD application to manage daily tasks.",
                "tech": "Python, SQLite",
                "difficulty": "Beginner",
                "value": "High",
                "duration": "1 week"
            },
            {
                "title": "E-commerce Backend",
                "description": "A REST API for product and order management.",
                "tech": "Node.js, Express, MongoDB",
                "difficulty": "Intermediate",
                "value": "Very High",
                "duration": "3 weeks"
            },
            {
                "title": "Real-time Chat Engine",
                "description": "Multi-user chat application with WebSockets.",
                "tech": "React, Socket.io, Firebase",
                "difficulty": "Advanced",
                "value": "Excellent",
                "duration": "1 month"
            }
        ]

    def _recommend_online(self, skills, target_role):
        prompt = f"""
        Recommend 3 projects (Beginner, Intermediate, Advanced) for a student with skills: {', '.join(skills)} 
        targeting {target_role}.
        
        Provide a JSON list of objects, each with: title, description, tech, difficulty, value, duration.
        """
        import json
        response = ai_engine.get_completion(prompt, system_prompt="You are a technical project mentor. Return ONLY JSON.")
        try:
            return json.loads(response)
        except:
            return self._recommend_offline(skills, target_role)

project_mentor = ProjectMentor()
