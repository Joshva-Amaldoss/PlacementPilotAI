# PlacementPilot AI 🚀

PlacementPilot AI is an intelligent placement preparation and career mentoring platform for college students. It helps students analyze their skills, identify gaps, generate roadmaps, and prepare for interviews using a hybrid AI architecture.

## Features
- **Skill Analyzer**: Holistic profile analysis and readiness scoring.
- **Placement Roadmap**: 30/60/90 day preparation plans.
- **AI Project Mentor**: Personalized project recommendations.
- **Resume Analyzer**: ATS score and keyword optimization.
- **Interview Assistant**: Mock interviews with AI feedback.
- **Career Mentor Chat**: Interactive career guidance.
- **Hybrid AI**: Seamlessly switches between OpenAI and Offline Smart Mode.

## Setup

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. (Optional) Add your OpenAI API Key in a `.env` file:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
4. Run the application:
   ```bash
   streamlit run app/main.py
   ```

## Technology Stack
- **Frontend**: Streamlit
- **Backend**: Python
- **AI**: OpenAI API / Local Heuristics (Scikit-learn)
- **Data Visualization**: Plotly
- **Reports**: ReportLab
