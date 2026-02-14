# 🚀 Quick Reference Card

## Installation (One Command)
```bash
pip install streamlit pandas numpy && streamlit run app.py
```

## The 30-Second Pitch
"Universal Triage Protocol uses survival optimization to maximize lives saved in any resource setting. It calculates who benefits most from immediate care and prioritizes accordingly. Plus, Fortress mode ensures it never fails completely."

## Demo Sequence (60 seconds)
1. **STEMI Case** (15s) → Show risk scoring + action plans
2. **Fortress Mode** (10s) → Simulate failure, show graceful degradation
3. **Mass Casualty** (25s) → Generate patients, show "Additional Lives: 3"
4. **Close** (10s) → "Offline, fast, optimized for real-world use"

## Key Features
- ✅ Three modes: High Resource, Low Resource, Mass Casualty
- ✅ Survival optimization algorithm (maximize lives saved)
- ✅ Fortress mode (graceful degradation)
- ✅ Experience-adaptive actions (Beginner/Intermediate/Expert)
- ✅ Works offline, <1 second per patient

## File Structure
```
app.py                 # Main UI
triage_engine.py       # Scoring logic
mass_casualty.py       # Survival optimization
action_generator.py    # Clinical actions
fortress_mode.py       # Fallback system
```

## Scoring Logic
```
STEMI: chest pain + sweating + age >50 → +3
Respiratory: RR >30 or SpO2 <90 → +3
Shock: SBP <90 → +3
Unconscious → +3

Score ≥8 = Critical
Score 6-7 = High
Score 3-5 = Medium
Score <3 = Low
```

## Survival Optimization
```python
priority_score = survival_with_care - survival_without_care
Sort by priority_score (descending)
Treat highest delta first
```

## Demo Buttons
- **STEMI Case**: 58yo male, chest pain, sweating
- **Low Resource Case**: 3yo, fever, altered consciousness
- **Mass Casualty**: Generates 20 synthetic patients

## Troubleshooting
| Problem | Solution |
|---------|----------|
| App won't start | `pip install streamlit pandas numpy` |
| Port in use | `streamlit run app.py --server.port 8502` |
| Import error | Check you're in correct directory |
| Crash during demo | Ctrl+C, restart with `streamlit run app.py` |

## Judge Questions - Quick Answers

**"Is this real ML?"**
→ "Rule-based for the prototype. The innovation is survival optimization."

**"How does survival optimization work?"**
→ "We calculate who benefits most from care and treat them first to maximize total lives saved."

**"What if it fails?"**
→ "Fortress mode - automatic fallback to vital-sign-only scoring."

**"Can it scale?"**
→ "50+ patients instantly. All local processing."

## The Money Shot
Point to mass casualty results:
```
Lives saved (optimized): 15.3
Lives saved (baseline): 12.1
Additional lives: 3.2
```

Say: **"That's three people who go home to their families."**

## What Makes This Special
1. **Survival Optimization**: Not just triage - mathematically maximize lives saved
2. **Resource Flexibility**: Works in ER or field clinic
3. **Fortress Mode**: Graceful degradation, never fails
4. **Offline**: No APIs, no latency, no dependencies
5. **Fast**: <1 second per patient

## Technical Specs
- Python 3.8+
- Streamlit + pandas + numpy
- No ML models (rule-based)
- No cloud (runs locally)
- No database (synthetic data)

## Commands Cheat Sheet
```bash
# Install
pip install -r requirements.txt

# Test
python test_system.py

# Run
streamlit run app.py

# Run on different port
streamlit run app.py --server.port 8502

# Stop
Ctrl+C
```

## Confidence Checklist
- ✅ System works
- ✅ Demo practiced
- ✅ Innovation clear (survival optimization)
- ✅ Fallback unique (Fortress mode)
- ✅ Answers prepared

## Remember
- Show, don't tell
- Lead with impact ("3 additional lives")
- Be honest about limitations
- Focus on innovation (survival optimization)
- Stay calm, you've got this! 🚀

---

**Print this card and keep it with you during the demo!**
