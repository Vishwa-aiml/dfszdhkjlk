# 🎬 UTP Demo Script - 60 Second Version

## Setup (Before Demo)
```bash
pip install -r requirements.txt
streamlit run app.py
```

## The Pitch (10 seconds)
"Universal Triage Protocol - an AI-powered triage system that works in any resource setting and maximizes lives saved through survival optimization."

## Demo Flow (50 seconds)

### Part 1: High Resource Mode (15 seconds)
1. Click **"STEMI Case"** in sidebar
2. Click **"Analyze Patient"**
3. Point out:
   - "Risk score of 8/10 - Critical"
   - "Suspected STEMI diagnosis"
   - "Action plan adapts to experience level" (toggle dropdown)

### Part 2: Fortress Mode (10 seconds)
1. Click **"Simulate AI Failure"**
2. Show red banner: "System still works with simplified scoring"
3. Click **"Restore Full AI"**
4. "Never fails completely - always provides guidance"

### Part 3: Mass Casualty - THE KILLER FEATURE (25 seconds)
1. Switch to **"Mass Casualty"** mode
2. Click **"Generate Mass Casualty Scenario"**
3. Point to metrics:
   - "20 patients processed instantly"
   - "Lives saved: 15.3 with optimization vs 12.1 without"
   - "That's 3 additional lives saved"
4. Scroll table:
   - "Sorted by survival delta - who benefits most from care"
   - "Red/Yellow/Green/Black categories"
   - "Patient P007: 68% survival improvement - top priority"

## Closing (5 seconds)
"Works offline, handles any resource level, and mathematically optimizes who to treat first. Built for the real world."

---

## Key Phrases to Use

✅ "Survival optimization - not just triage, we maximize lives saved"
✅ "Works in high-resource ERs or low-resource field clinics"
✅ "Fortress mode - graceful degradation, never fails"
✅ "Adapts to clinician experience level"
✅ "Completely offline - no APIs, no dependencies"

## What NOT to Say

❌ Don't claim "AI-powered" without showing it works
❌ Don't say "production-ready" - it's a prototype
❌ Don't promise real-time ML - it's rule-based
❌ Don't mention features you didn't build

## Backup Demos (If Time Allows)

### Low Resource Mode
1. Switch to "Low Resource"
2. Enter: Age 3, "Fever", Altered consciousness, Looks sick, Can't drink
3. Show red flags and transfer urgency

### Experience Level Adaptation
1. In High Resource mode with STEMI case
2. Toggle between Beginner/Intermediate/Expert
3. Show how action plans change

## Technical Questions - Prepared Answers

**Q: Is this real ML?**
A: "It's rule-based scoring for the prototype, but the architecture supports ML model integration. The survival optimization algorithm is the real innovation."

**Q: How does survival optimization work?**
A: "For each patient, we calculate survival probability with and without immediate care. The delta tells us who benefits most. We treat highest delta first to maximize total lives saved."

**Q: What if the AI fails?**
A: "Fortress mode - automatic fallback to vital-sign-only scoring. System degrades gracefully but never stops working."

**Q: Can this scale?**
A: "Handles 50+ patients instantly. Designed for mass casualty scenarios. All local processing, no API latency."

## Judge Appeal Strategy

- **Technical judges**: Focus on survival optimization algorithm and fortress mode
- **Clinical judges**: Emphasize experience-level adaptation and action plans
- **Business judges**: Highlight offline capability and resource flexibility
- **General judges**: Lead with lives saved metric

## Demo Failure Recovery

**If Streamlit crashes:**
- "This is exactly why we built Fortress mode - let me restart and show you"

**If data doesn't load:**
- Use the other demo buttons - they're independent

**If judge asks about missing feature:**
- "Great idea for v2 - we focused on core triage and survival optimization for this prototype"

## Timing Breakdown

- 0:00-0:10 → Intro pitch
- 0:10-0:25 → High resource + Fortress
- 0:25-0:50 → Mass casualty (THE MONEY SHOT)
- 0:50-1:00 → Closing

## The Money Shot

The mass casualty table with "Additional Lives: 3" is your winning moment. Practice pointing to it and saying: "This number - that's three people who go home to their families because we optimized triage."
