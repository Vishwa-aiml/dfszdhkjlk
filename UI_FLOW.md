# 🖥️ UI Flow Diagram

## Application Layout

```
┌─────────────────────────────────────────────────────────────────┐
│                    🏥 Universal Triage Protocol                 │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────┐  ┌──────────────────────────────────────────┐
│   SIDEBAR        │  │         MAIN CONTENT AREA                │
│                  │  │                                          │
│ ┌──────────────┐ │  │  ┌────────────────────────────────────┐ │
│ │ Mode Selector│ │  │  │                                    │ │
│ │ ○ High Res   │ │  │  │     MODE-SPECIFIC CONTENT          │ │
│ │ ○ Low Res    │ │  │  │                                    │ │
│ │ ○ Mass Cas   │ │  │  │  (Changes based on mode selected)  │ │
│ └──────────────┘ │  │  │                                    │ │
│                  │  │  └────────────────────────────────────┘ │
│ ┌──────────────┐ │  │                                          │
│ │ Experience   │ │  │  ┌────────────────────────────────────┐ │
│ │ ▼ Beginner   │ │  │  │                                    │ │
│ └──────────────┘ │  │  │        RESULTS AREA                │ │
│                  │  │  │                                    │ │
│ ┌──────────────┐ │  │  │  (Appears after analysis)          │ │
│ │🔴 Simulate   │ │  │  │                                    │ │
│ │   AI Failure │ │  │  └────────────────────────────────────┘ │
│ └──────────────┘ │  │                                          │
│                  │  │                                          │
│ ┌──────────────┐ │  │                                          │
│ │ Demo Cases   │ │  │                                          │
│ │ • STEMI      │ │  │                                          │
│ │ • Low Res    │ │  │                                          │
│ │ • Mass Cas   │ │  │                                          │
│ └──────────────┘ │  │                                          │
└──────────────────┘  └──────────────────────────────────────────┘
```

## High Resource Mode Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    HIGH RESOURCE MODE                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │   Column 1   │  │   Column 2   │  │   Column 3   │    │
│  │              │  │              │  │              │    │
│  │ Age: [55]    │  │ SBP: [120]   │  │ SpO2: [98]   │    │
│  │ Gender: [M]  │  │ DBP: [80]    │  │ Temp: [37.0] │    │
│  │ ☑ Chest Pain │  │ HR: [80]     │  │ ☑ Sweating   │    │
│  │ ☑ SOB        │  │ RR: [16]     │  │ ☑ Conscious  │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                             │
│              ┌──────────────────────────┐                  │
│              │  🔍 Analyze Patient      │                  │
│              └──────────────────────────┘                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      RESULTS                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🔴 Risk Level: Critical                                    │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ Risk Score   │  │ Confidence   │  │ Time to Det. │    │
│  │    8/10      │  │     95%      │  │  < 15 min    │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                             │
│  Suspected Diagnosis:                                       │
│  • STEMI (ST-Elevation Myocardial Infarction)              │
│  • Acute Coronary Syndrome                                  │
│                                                             │
│  ─────────────────────────────────────────────────────────  │
│                                                             │
│  📋 Clinical Action Plan                                    │
│  [Experience-specific actions displayed here]               │
│                                                             │
│  ─────────────────────────────────────────────────────────  │
│                                                             │
│  🧠 Explainability                                          │
│  Chest pain + diaphoresis + age >50 suggests cardiac event  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Low Resource Mode Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    LOW RESOURCE MODE                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────────────┐  ┌──────────────────────┐       │
│  │     Column 1         │  │     Column 2         │       │
│  │                      │  │                      │       │
│  │ Age: [35]            │  │ RR: [0] (optional)   │       │
│  │ Chief Complaint:     │  │ ○ Yes ● No ○ Altered│       │
│  │ [Fever and cough]    │  │ (Conscious?)         │       │
│  │ ☑ Looks Very Sick?   │  │ ☑ Can Drink?         │       │
│  │                      │  │ ☐ Vomiting?          │       │
│  └──────────────────────┘  └──────────────────────┘       │
│                                                             │
│              ┌──────────────────────────┐                  │
│              │  🔍 Assess Patient       │                  │
│              └──────────────────────────┘                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      RESULTS                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🟠 Risk Level: High                                        │
│                                                             │
│  ┌──────────────────────┐  ┌──────────────────────┐       │
│  │   🚨 Red Flags       │  │  Immediate Actions   │       │
│  │                      │  │                      │       │
│  │ ⚠️ Altered mental    │  │ • Urgent assessment  │       │
│  │    status            │  │ • IV fluids          │       │
│  │ ⚠️ Appears severely  │  │ • Oxygen if avail.   │       │
│  │    ill               │  │                      │       │
│  └──────────────────────┘  └──────────────────────┘       │
│                                                             │
│  Transfer Urgency: URGENT - Within 1 hour                   │
│                                                             │
│  ─────────────────────────────────────────────────────────  │
│                                                             │
│  📋 Clinical Guidance                                       │
│  [Experience-specific guidance displayed here]              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Mass Casualty Mode Flow

```
┌─────────────────────────────────────────────────────────────┐
│                   MASS CASUALTY MODE                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────────────┐  ┌──────────────────────┐       │
│  │ Number of Patients   │  │ Severity Mix         │       │
│  │ ━━━━━━●━━━━━━━━━━   │  │ ▼ Balanced           │       │
│  │        20            │  │                      │       │
│  └──────────────────────┘  └──────────────────────┘       │
│                                                             │
│              ┌──────────────────────────────┐              │
│              │ 🚨 Generate Mass Casualty    │              │
│              │         Scenario             │              │
│              └──────────────────────────────┘              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      RESULTS                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐     │
│  │  Total   │ │  Lives   │ │  Lives   │ │Additional│     │
│  │ Patients │ │  Saved   │ │  Saved   │ │  Lives   │     │
│  │    20    │ │ (Optim.) │ │(Baseline)│ │    3.2   │     │
│  │          │ │   15.3   │ │   12.1   │ │    ↑     │     │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘     │
│                                                             │
│  ─────────────────────────────────────────────────────────  │
│                                                             │
│  📊 Prioritized Patient List                                │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │Rank│ID  │Age│Injury        │Surv w/o│Surv w/│Score │ │ │
│  ├───────────────────────────────────────────────────────┤ │
│  │ 1  │P007│45 │Internal bleed│  32%   │ 78%   │0.460 │ │ │
│  │ 2  │P012│28 │Penetrating   │  41%   │ 82%   │0.410 │ │ │
│  │ 3  │P003│67 │Severe burn   │  28%   │ 65%   │0.370 │ │ │
│  │ 4  │P015│52 │Head injury   │  35%   │ 71%   │0.360 │ │ │
│  │ 5  │P009│19 │Crush injury  │  48%   │ 79%   │0.310 │ │ │
│  │ ...│... │...│...           │  ...   │ ...   │ ...  │ │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
│  ─────────────────────────────────────────────────────────  │
│                                                             │
│  📈 Survival Optimization Analysis                          │
│  [Algorithm explanation and category distribution]          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Fortress Mode Activation

```
NORMAL STATE:
┌─────────────────────────────────────────────────────────────┐
│  Sidebar                                                    │
│  ┌──────────────────────────┐                              │
│  │  🔴 Simulate AI Failure  │  ← Click this                │
│  └──────────────────────────┘                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
                    [3 second delay]
                            ↓
FORTRESS MODE ACTIVE:
┌─────────────────────────────────────────────────────────────┐
│  🛡️ FORTRESS MODE ACTIVE                                    │
│  Using simplified vital-sign-only scoring                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Sidebar                                                    │
│  ┌──────────────────────────┐                              │
│  │ 🛡️ FORTRESS MODE ACTIVE  │                              │
│  └──────────────────────────┘                              │
│  ┌──────────────────────────┐                              │
│  │  ✅ Restore Full AI      │  ← Click to restore          │
│  └──────────────────────────┘                              │
│                                                             │
│  [System continues to work with simplified scoring]         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Demo Button Flow

```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar - Demo Cases                                       │
│  ┌──────────────────────────┐                              │
│  │  📋 Demo Cases           │                              │
│  │  ┌────────────────────┐  │                              │
│  │  │  STEMI Case        │  │ ← Click                      │
│  │  └────────────────────┘  │                              │
│  │  ┌────────────────────┐  │                              │
│  │  │  Low Resource Case │  │                              │
│  │  └────────────────────┘  │                              │
│  │  ┌────────────────────┐  │                              │
│  │  │  Mass Casualty     │  │                              │
│  │  └────────────────────┘  │                              │
│  └──────────────────────────┘                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
                  [Auto-fills form data]
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  Form pre-populated with demo data                          │
│  User just needs to click "Analyze Patient"                 │
└─────────────────────────────────────────────────────────────┘
```

## Experience Level Adaptation

```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar                                                    │
│  ┌──────────────────────────┐                              │
│  │  Clinical Experience:    │                              │
│  │  ▼ Beginner              │  ← Change this               │
│  └──────────────────────────┘                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  BEGINNER: Step-by-step with explanations                   │
│  ───────────────────────────────────────────────────────    │
│  1. Call for help - Alert senior clinician immediately      │
│     Why: This patient needs urgent care                     │
│  2. ABCs - Check Airway, Breathing, Circulation             │
│     Why: Ensures basic life support                         │
│  ...                                                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  INTERMEDIATE: Concise actions                              │
│  ───────────────────────────────────────────────────────    │
│  • Activate emergency response                              │
│  • Continuous monitoring                                    │
│  • Large-bore IV access x2                                  │
│  • 12-lead ECG < 10 min                                     │
│  ...                                                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  EXPERT: Checklist                                          │
│  ───────────────────────────────────────────────────────    │
│  ☐ ECG < 10 min  ☐ ASA 325mg  ☐ Dual antiplatelet         │
│  ☐ Anticoagulation  ☐ Cath lab activated  ☐ D2B < 90 min  │
│  ...                                                        │
└─────────────────────────────────────────────────────────────┘
```

## Color Coding

```
Risk Levels:
🔴 Critical  - Red banner, urgent actions
🟠 High      - Orange banner, priority care
🟡 Medium    - Yellow banner, monitor closely
🟢 Low       - Green banner, routine care

Mass Casualty Categories:
🔴 Red       - Immediate (highest priority)
🟡 Yellow    - Delayed (can wait briefly)
🟢 Green     - Minor (walking wounded)
⚫ Black     - Expectant (minimal survival chance)

Status Indicators:
🛡️ Fortress Mode Active
✅ System Restored
🚨 Emergency Alert
📋 Clinical Actions
🧠 Explainability
📊 Data Visualization
```

## Responsive Behavior

- Sidebar: Always visible, collapsible on mobile
- Main content: Adapts to screen width
- Columns: Stack vertically on narrow screens
- Tables: Horizontal scroll on mobile
- Buttons: Full width on mobile

## User Journey

```
1. Open app → See sidebar with mode selector
2. Select mode → Main content updates
3. Choose experience level → Actions will adapt
4. Click demo button (optional) → Form pre-fills
5. Enter/review data → Click analyze button
6. View results → Risk level, diagnosis, actions
7. Try Fortress mode → See graceful degradation
8. Switch modes → Explore other capabilities
```

This UI is designed for:
- ✅ Clarity (obvious what to do)
- ✅ Speed (minimal clicks)
- ✅ Reliability (clear feedback)
- ✅ Demo-friendliness (one-click examples)
