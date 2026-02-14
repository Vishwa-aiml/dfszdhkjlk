# Universal Triage Protocol (UTP)

## 🚀 Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🎯 Features

### Three Operating Modes

1. **High Resource Mode**
   - Complete vital signs assessment
   - Advanced diagnostic suggestions
   - Risk scoring with confidence levels
   - Time-to-deterioration estimates

2. **Low Resource Mode**
   - Minimal data requirements
   - Proxy indicators for missing vitals
   - Red flag identification
   - Transfer urgency guidance

3. **Mass Casualty Mode**
   - Batch patient generation
   - Survival delta optimization
   - Automatic prioritization (Red/Yellow/Green/Black)
   - Lives saved calculation

### Key Capabilities

- **Survival Optimization Algorithm**: Calculates `priority_score = survival_with - survival_without` to maximize lives saved
- **Fortress Mode**: Automatic fallback to simplified vital-sign-only scoring when AI fails
- **Experience-Adaptive Actions**: Tailored clinical guidance for Beginner/Intermediate/Expert levels
- **Demo Cases**: One-click loading of STEMI, low-resource, and mass casualty scenarios

## 📋 Demo Script (2 Minutes)

### Minute 1: Core Functionality
1. **High Resource Mode** - Click "STEMI Case" demo
   - Show risk scoring and diagnosis
   - Highlight action plan adaptation by experience level
   - Point out confidence and time-to-deterioration

2. **Fortress Mode** - Click "Simulate AI Failure"
   - Show banner activation
   - Explain fallback to vital-sign-only scoring
   - Restore full AI

### Minute 2: Survival Optimization
3. **Mass Casualty Mode** - Generate 20 patients
   - Show survival delta calculation
   - Highlight prioritized patient list
   - Point out "Additional Lives" metric
   - Explain Red/Yellow/Green/Black categories

### Key Talking Points
- "Works completely offline - no APIs, no cloud dependencies"
- "Survival optimization: we don't just triage, we maximize lives saved"
- "Fortress mode ensures the system never fails completely"
- "Adapts to resource availability and clinician experience"

## 🏗️ Architecture

```
app.py                 # Main Streamlit UI
triage_engine.py       # Rule-based scoring logic
mass_casualty.py       # Survival optimization engine
fortress_mode.py       # Fallback mode handler
action_generator.py    # Clinical action plans
utils.py              # Helper functions
```

## 🧠 Triage Logic

### High Resource Scoring
- STEMI detection: chest pain + sweating + age >50 → +3 points
- Respiratory distress: RR >30 or SpO2 <90 → +3 points
- Shock: SBP <90 → +3 points
- Altered consciousness → +3 points
- Score ≥8 = Critical, 6-7 = High, 3-5 = Medium, <3 = Low

### Low Resource Scoring
- Unconscious → +3 points
- Altered mental status → +2 points
- Looks very sick → +2 points
- RR >30 → +2 points
- Unable to drink/vomiting → +1 point

### Mass Casualty Algorithm
```python
For each patient:
    survival_without = baseline probability
    survival_with = improved probability with care
    priority_score = survival_with - survival_without

Sort by priority_score (descending)
Allocate resources to highest delta first

Categories:
    Black: survival_with < 10%
    Red: priority_score > 0.25 AND survival_with > 50%
    Yellow: priority_score > 0.15 OR survival_without < 70%
    Green: all others
```

## 🛡️ Fortress Mode

When activated:
- Disables advanced pattern recognition
- Falls back to simple vital-sign thresholds
- Maintains core triage functionality
- Shows clear status banner
- Can be restored with one click

## 🎓 Experience Levels

- **Beginner**: Step-by-step instructions with explanations
- **Intermediate**: Concise action lists with key details
- **Expert**: Checklist format for rapid execution

## 🔧 Customization

### Add New Diagnoses
Edit `triage_engine.py` and add scoring rules:
```python
if condition:
    score += points
    diagnoses.append("New Diagnosis")
    explanation_parts.append("Reasoning")
```

### Modify Survival Calculations
Edit `mass_casualty.py` in `calculate_survival_delta()` method

### Change Action Plans
Edit `action_generator.py` for each experience level

## 📊 Technical Specs

- **Performance**: <1 second inference time
- **Dependencies**: Only streamlit, pandas, numpy
- **Data**: Fully synthetic, no external datasets
- **Deployment**: Runs locally, no cloud required
- **Scalability**: Handles 50+ patients in mass casualty mode

## 🏆 Hackathon Highlights

✅ Three distinct modes working
✅ Survival optimization with clear metrics
✅ Fortress fallback demonstrated
✅ Experience-adaptive outputs
✅ Fast, offline, crash-proof
✅ Clean, professional UI
✅ Demo-ready with one-click cases

## 📝 License

Hackathon prototype - use freely for demonstration and development.
