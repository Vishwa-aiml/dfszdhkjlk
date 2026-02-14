class TriageEngine:
    """Rule-based triage engine with fortress fallback"""
    
    def assess_high_resource(self, patient_data, fortress_mode=False):
        """High resource mode assessment"""
        score = 0
        diagnoses = []
        explanation_parts = []
        
        # Extract data
        age = patient_data['age']
        chest_pain = patient_data['chest_pain']
        sob = patient_data['sob']
        sbp = patient_data['sbp']
        hr = patient_data['hr']
        rr = patient_data['rr']
        spo2 = patient_data['spo2']
        temp = patient_data['temp']
        sweating = patient_data['sweating']
        conscious = patient_data['conscious']
        
        # STEMI detection
        if chest_pain and sweating and age > 50:
            score += 3
            diagnoses.append("STEMI (ST-Elevation Myocardial Infarction)")
            explanation_parts.append("Chest pain + diaphoresis + age >50 suggests cardiac event")
        
        if chest_pain and (hr > 100 or hr < 50):
            score += 2
            if "STEMI" not in str(diagnoses):
                diagnoses.append("Acute Coronary Syndrome")
            explanation_parts.append("Abnormal heart rate with chest pain")
        
        # Respiratory distress
        if rr > 30 or spo2 < 90:
            score += 3
            diagnoses.append("Severe Respiratory Distress")
            explanation_parts.append(f"Critical respiratory parameters (RR={rr}, SpO2={spo2}%)")
        elif rr > 24 or spo2 < 94:
            score += 2
            diagnoses.append("Respiratory Compromise")
            explanation_parts.append("Moderate respiratory impairment")
        
        # Shock
        if sbp < 90:
            score += 3
            diagnoses.append("Shock/Hypotension")
            explanation_parts.append(f"Systolic BP {sbp} indicates shock state")
        elif sbp > 180:
            score += 2
            diagnoses.append("Hypertensive Emergency")
            explanation_parts.append(f"Severe hypertension (SBP={sbp})")
        
        # Altered consciousness
        if not conscious:
            score += 3
            diagnoses.append("Altered Mental Status")
            explanation_parts.append("Unconscious or altered consciousness")
        
        # Fever
        if temp > 38.5:
            score += 1
            diagnoses.append("Fever/Possible Sepsis")
            explanation_parts.append(f"Elevated temperature ({temp}°C)")
        
        # Tachycardia
        if hr > 120:
            score += 1
            explanation_parts.append(f"Tachycardia (HR={hr})")
        
        # Fortress mode: simplify scoring
        if fortress_mode:
            score = self._fortress_score_high(patient_data)
            explanation_parts = ["Fortress mode: vital-sign-only scoring"]
        
        # Determine risk level
        if score >= 8:
            risk_level = "Critical"
            time_to_deterioration = "< 15 minutes"
            confidence = 95
        elif score >= 6:
            risk_level = "High"
            time_to_deterioration = "< 1 hour"
            confidence = 85
        elif score >= 3:
            risk_level = "Medium"
            time_to_deterioration = "1-4 hours"
            confidence = 75
        else:
            risk_level = "Low"
            time_to_deterioration = "> 4 hours"
            confidence = 70
        
        if not diagnoses:
            diagnoses.append("No immediate life threats identified")
        
        return {
            'risk_score': min(score, 10),
            'risk_level': risk_level,
            'diagnoses': diagnoses,
            'confidence': confidence,
            'time_to_deterioration': time_to_deterioration,
            'explanation': " | ".join(explanation_parts) if explanation_parts else "Normal parameters"
        }
    
    def assess_low_resource(self, patient_data, fortress_mode=False):
        """Low resource mode with proxy indicators"""
        score = 0
        red_flags = []
        immediate_actions = []
        
        age = patient_data['age']
        conscious = patient_data['conscious']
        looks_sick = patient_data['looks_sick']
        rr = patient_data.get('rr')
        can_drink = patient_data['can_drink']
        vomiting = patient_data['vomiting']
        
        # Consciousness check
        if conscious == "No":
            score += 3
            red_flags.append("UNCONSCIOUS - Immediate resuscitation")
            immediate_actions.append("Airway management")
            immediate_actions.append("Check breathing and circulation")
        elif conscious == "Altered":
            score += 2
            red_flags.append("Altered mental status")
            immediate_actions.append("Assess for shock, hypoglycemia, infection")
        
        # General appearance
        if looks_sick:
            score += 2
            red_flags.append("Appears severely ill")
            immediate_actions.append("Urgent clinical assessment needed")
        
        # Respiratory rate proxy
        if rr and rr > 30:
            score += 2
            red_flags.append("Severe tachypnea - respiratory failure risk")
            immediate_actions.append("Oxygen if available")
        elif rr and rr < 8:
            score += 3
            red_flags.append("Bradypnea - respiratory failure")
            immediate_actions.append("Ventilatory support needed")
        
        # Dehydration indicators
        if not can_drink or vomiting:
            score += 1
            red_flags.append("Unable to tolerate oral intake")
            immediate_actions.append("IV fluids if available")
        
        # Age considerations
        if age < 1 or age > 65:
            score += 1
        
        # Fortress mode
        if fortress_mode:
            score = self._fortress_score_low(patient_data)
        
        # Determine risk and transfer urgency
        if score >= 6:
            risk_level = "Critical"
            transfer_urgency = "IMMEDIATE - Life-threatening"
        elif score >= 4:
            risk_level = "High"
            transfer_urgency = "URGENT - Within 1 hour"
        elif score >= 2:
            risk_level = "Medium"
            transfer_urgency = "Soon - Within 4 hours"
        else:
            risk_level = "Low"
            transfer_urgency = "Routine - Can wait"
        
        if not red_flags:
            red_flags.append("No immediate red flags")
        
        if not immediate_actions:
            immediate_actions.append("Continue monitoring")
            immediate_actions.append("Reassess if condition changes")
        
        return {
            'risk_level': risk_level,
            'risk_score': min(score, 10),
            'red_flags': red_flags,
            'immediate_actions': immediate_actions,
            'transfer_urgency': transfer_urgency
        }
    
    def _fortress_score_high(self, data):
        """Simplified fortress scoring"""
        score = 0
        if data['sbp'] < 90: score += 3
        if data['spo2'] < 90: score += 3
        if data['rr'] > 30: score += 2
        if not data['conscious']: score += 3
        return score
    
    def _fortress_score_low(self, data):
        """Simplified fortress scoring for low resource"""
        score = 0
        if data['conscious'] == "No": score += 3
        if data['looks_sick']: score += 2
        if data.get('rr') and data['rr'] > 30: score += 2
        return score
