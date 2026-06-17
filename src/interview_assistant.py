import random
from .ai_engine import ai_engine

class InterviewAssistant:
    def get_questions(self, role="Software Engineer", mode="mixed"):
        if ai_engine.is_online:
            return self._get_questions_online(role, mode)
        else:
            return self._get_questions_offline(role, mode)

    def _get_questions_offline(self, role, mode):
        hr = ["Tell me about yourself.", "Why should we hire you?", "What are your career goals?"]
        tech = ["Explain OOPS concepts.", "What is a deadlock?", "How does a hash map work?"]
        behavioral = ["Describe a time you failed.", "How do you handle deadlines?"]
        
        return {"hr": hr, "tech": tech, "behavioral": behavioral}

    def _get_questions_online(self, role, mode):
        prompt = f"Generate 3 HR, 3 Technical, and 3 Behavioral questions for a {role} interview."
        import json
        response = ai_engine.get_completion(prompt, system_prompt="You are an expert interviewer. Return ONLY JSON with keys 'hr', 'tech', 'behavioral' (each a list of strings).")
        try:
            return json.loads(response)
        except:
            return self._get_questions_offline(role, mode)

    def evaluate_answer(self, question, answer):
        if ai_engine.is_online:
            prompt = f"Question: {question}\nAnswer: {answer}\nEvaluate the answer and provide a score (0-10) and feedback."
            import json
            response = ai_engine.get_completion(prompt, system_prompt="You are an interview evaluator. Return ONLY JSON with 'score' and 'feedback'.")
            try:
                return json.loads(response)
            except:
                return {"score": 5, "feedback": "Good attempt. Try to be more specific with examples."}
        else:
            score = 7 if len(answer.split()) > 20 else 4
            return {"score": score, "feedback": "Evaluation limited in offline mode. Your answer length suggests " + ("good depth." if score > 5 else "you should provide more detail.")}

interview_assistant = InterviewAssistant()
