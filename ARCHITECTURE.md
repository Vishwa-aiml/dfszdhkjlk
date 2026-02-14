# 🏗️ System Architecture

## Component Overview

```
┌─────────────────────────────────────────────────────────────┐
│                         app.py                              │
│                    (Streamlit UI Layer)                     │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ High Resource│  │ Low Resource │  │Mass Casualty │    │
│  │    Mode      │  │    Mode      │  │    Mode      │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   Core Engine Layer                         │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           triage_engine.py                           │  │
│  │  • assess_high_resource()                            │  │
│  │  • assess_low_resource()                             │  │
│  │  • Rule-based scoring                                │  │
│  │  • Fortress fallback logic                           │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         mass_casualty.py                             │  │
│  │  • generate_patients()                               │  │
│  │  • calculate_survival_delta()                        │  │
│  │  • Survival optimization algorithm                   │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         action_generator.py                          │  │
│  │  • generate_actions()                                │  │
│  │  • Experience-level adaptation                       │  │
│  │  • Clinical protocol templates                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         fortress_mode.py                             │  │
│  │  • activate() / deactivate()                         │  │
│  │  • Graceful degradation                              │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### High Resource Mode
```
User Input → Triage Engine → Risk Scoring → Action Generator → Display
     ↓                              ↓
Fortress Check              Explainability
```

### Low Resource Mode
```
Minimal Input → Proxy Logic → Red Flags → Transfer Urgency → Actions
                     ↓
              Missing Data Handling
```

### Mass Casualty Mode
```
Generate Patients → Calculate Survival Probabilities → Compute Delta
                                                            ↓
                                                    Sort by Priority
                                                            ↓
                                                    Assign Categories
                                                            ↓
                                                    Display Results
```

## Scoring Algorithm

### High Resource Scoring
```python
score = 0

# STEMI Detection
if chest_pain AND sweating AND age > 50:
    score += 3

# Respiratory Distress
if RR > 30 OR SpO2 < 90:
    score += 3

# Shock
if SBP < 90:
    score += 3

# Altered Consciousness
if not conscious:
    score += 3

# Risk Levels
if score >= 8: CRITICAL
elif score >= 6: HIGH
elif score >= 3: MEDIUM
else: LOW
```

### Survival Optimization Algorithm
```python
for each patient:
    # Base survival without immediate care
    survival_without = baseline_probability(severity)
    
    # Improved survival with optimal care
    survival_with = improved_probability(severity, resources)
    
    # Priority score = benefit from treatment
    priority_score = survival_with - survival_without
    
# Sort patients by priority_score (descending)
sorted_patients = sort(patients, key=priority_score, reverse=True)

# Assign categories
for patient in sorted_patients:
    if survival_with < 0.10:
        category = BLACK  # Expectant
    elif priority_score > 0.25 AND survival_with > 0.50:
        category = RED    # Immediate
    elif priority_score > 0.15 OR survival_without < 0.70:
        category = YELLOW # Delayed
    else:
        category = GREEN  # Minor
```

## Fortress Mode Logic

```
Normal Operation:
    ┌─────────────┐
    │ Full Scoring│
    │ + ML Logic  │
    │ + Patterns  │
    └─────────────┘

Fortress Mode (AI Failure):
    ┌─────────────┐
    │ Vital Signs │
    │ Only        │
    │ Simple Rules│
    └─────────────┘
         ↓
    Still Functional
    Reduced Precision
    Core Safety Maintained
```

## Experience Level Adaptation

```
Input: Clinical Assessment + Experience Level

Beginner:
    → Step-by-step instructions
    → Explanations for each step
    → "Why" rationale included

Intermediate:
    → Concise action lists
    → Key details only
    → Protocol shortcuts

Expert:
    → Checklist format
    → Minimal text
    → Rapid execution focus
```

## State Management

```python
session_state = {
    'fortress_active': bool,      # Fortress mode status
    'mode': str,                  # Current operating mode
    'demo_case': str,             # Active demo case
    'mass_casualty_results': dict # Cached MC results
}
```

## Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| High Resource Assessment | <100ms | Rule-based scoring |
| Low Resource Assessment | <50ms | Simplified logic |
| Generate 20 Patients | <200ms | Synthetic data |
| Calculate Survival Delta | <300ms | Sorting + categorization |
| Generate 50 Patients | <500ms | Scales linearly |
| Action Plan Generation | <50ms | Template-based |
| Fortress Mode Switch | 3s | Intentional delay for demo |

## Dependencies

```
streamlit (1.31.0)
    ↓
pandas (2.2.0)
    ↓
numpy (1.26.3)
```

No external APIs, no ML models, no cloud services.

## Extensibility Points

### Add New Diagnosis Rules
Location: `triage_engine.py`
```python
if condition:
    score += points
    diagnoses.append("New Diagnosis")
    explanation_parts.append("Reasoning")
```

### Modify Survival Calculations
Location: `mass_casualty.py`
```python
def calculate_survival_delta(self, patients, fortress_mode=False):
    # Adjust probability ranges here
    if patient['severity'] == 'custom':
        survival_without = custom_logic()
        survival_with = custom_logic()
```

### Add Experience Levels
Location: `action_generator.py`
```python
def _custom_level_actions(self, ...):
    # New experience level logic
```

### Custom Fortress Fallback
Location: `fortress_mode.py`
```python
def custom_fallback_logic(self):
    # Alternative degradation strategy
```

## Security Considerations

- No external data transmission
- No user data storage
- No authentication required (demo)
- All processing local
- Synthetic data only

## Scalability

- Current: 50 patients in <1 second
- Theoretical: 1000+ patients (limited by UI rendering)
- Bottleneck: Streamlit dataframe display, not computation
- Solution: Pagination or virtual scrolling for production

## Testing Strategy

```
test_system.py
    ├── test_high_resource()
    ├── test_low_resource()
    ├── test_mass_casualty()
    ├── test_fortress_mode()
    ├── test_action_generator()
    └── test_fortress_fallback()
```

All tests verify:
- Correct output types
- Valid risk levels
- Non-empty results
- Fortress mode functionality
