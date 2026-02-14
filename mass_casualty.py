import random
import pandas as pd

class MassCasualtyEngine:
    """Mass casualty triage with survival optimization"""
    
    def generate_patients(self, num_patients, severity_mix):
        """Generate synthetic patient data"""
        patients = []
        
        # Adjust severity distribution
        if severity_mix == "Mostly Minor":
            severity_weights = [0.6, 0.25, 0.10, 0.05]  # Green, Yellow, Red, Black
        elif severity_mix == "Mostly Severe":
            severity_weights = [0.15, 0.25, 0.45, 0.15]
        else:  # Balanced
            severity_weights = [0.35, 0.35, 0.25, 0.05]
        
        injuries = {
            'minor': ['Laceration', 'Contusion', 'Sprain', 'Minor burn', 'Abrasion'],
            'moderate': ['Fracture', 'Moderate burn', 'Concussion', 'Deep laceration', 'Chest contusion'],
            'severe': ['Penetrating trauma', 'Severe burn', 'Head injury', 'Internal bleeding', 'Crush injury'],
            'critical': ['Massive hemorrhage', 'Airway obstruction', 'Tension pneumothorax', 'Cardiac arrest', 'Severe TBI']
        }
        
        for i in range(num_patients):
            # Determine severity category
            severity = random.choices(
                ['minor', 'moderate', 'severe', 'critical'],
                weights=severity_weights
            )[0]
            
            # Generate patient
            patient = {
                'id': f"P{i+1:03d}",
                'age': random.randint(5, 85),
                'injury': random.choice(injuries[severity]),
                'severity': severity
            }
            
            patients.append(patient)
        
        return patients
    
    def calculate_survival_delta(self, patients, fortress_mode=False):
        """Calculate survival optimization priorities"""
        results = []
        
        for patient in patients:
            # Base survival probability (without optimal care)
            if patient['severity'] == 'minor':
                survival_without = random.uniform(0.85, 0.98)
                survival_with = random.uniform(0.95, 0.99)
            elif patient['severity'] == 'moderate':
                survival_without = random.uniform(0.60, 0.85)
                survival_with = random.uniform(0.80, 0.95)
            elif patient['severity'] == 'severe':
                survival_without = random.uniform(0.25, 0.60)
                survival_with = random.uniform(0.55, 0.85)
            else:  # critical
                survival_without = random.uniform(0.05, 0.30)
                survival_with = random.uniform(0.15, 0.50)
            
            # Fortress mode: reduce precision
            if fortress_mode:
                survival_without = round(survival_without * 2) / 2
                survival_with = round(survival_with * 2) / 2
            
            # Calculate priority score (survival delta)
            priority_score = survival_with - survival_without
            
            # Assign triage category based on survival probabilities
            if survival_with < 0.10:
                category = "Black"  # Expectant
            elif priority_score > 0.25 and survival_with > 0.50:
                category = "Red"  # Immediate
            elif priority_score > 0.15 or survival_without < 0.70:
                category = "Yellow"  # Delayed
            else:
                category = "Green"  # Minor
            
            results.append({
                'Patient ID': patient['id'],
                'Age': patient['age'],
                'Injury': patient['injury'],
                'Survival w/o Care': f"{survival_without:.2%}",
                'Survival w/ Care': f"{survival_with:.2%}",
                'Priority Score': f"{priority_score:.3f}",
                'Category': category,
                'priority_numeric': priority_score,
                'survival_with_numeric': survival_with,
                'survival_without_numeric': survival_without
            })
        
        # Sort by priority score (descending)
        results.sort(key=lambda x: x['priority_numeric'], reverse=True)
        
        # Add rank
        for idx, result in enumerate(results, 1):
            result['Rank'] = idx
        
        # Calculate lives saved
        lives_saved_optimized = sum(r['survival_with_numeric'] for r in results)
        lives_saved_baseline = sum(r['survival_without_numeric'] for r in results)
        
        # Create dataframe for display
        df = pd.DataFrame(results)
        display_columns = ['Rank', 'Patient ID', 'Age', 'Injury', 'Survival w/o Care', 
                          'Survival w/ Care', 'Priority Score', 'Category']
        df_display = df[display_columns]
        
        return {
            'patient_dataframe': df_display,
            'total_patients': len(patients),
            'lives_saved_optimized': round(lives_saved_optimized, 1),
            'lives_saved_baseline': round(lives_saved_baseline, 1),
            'raw_results': results
        }
