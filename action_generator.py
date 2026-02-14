class ActionGenerator:
    """Generate clinical action plans based on experience level"""
    
    def generate_actions(self, assessment_result, experience_level):
        """Generate appropriate action plan"""
        risk_level = assessment_result.get('risk_level', 'Medium')
        
        if 'diagnoses' in assessment_result:
            # High resource mode
            return self._generate_high_resource_actions(assessment_result, experience_level)
        else:
            # Low resource mode
            return self._generate_low_resource_actions(assessment_result, experience_level)
    
    def _generate_high_resource_actions(self, result, experience):
        """Generate actions for high resource mode"""
        diagnoses = result['diagnoses']
        risk_level = result['risk_level']
        
        # Check for cardiac emergency
        is_cardiac = any('STEMI' in d or 'Coronary' in d for d in diagnoses)
        is_respiratory = any('Respiratory' in d for d in diagnoses)
        is_shock = any('Shock' in d or 'Hypotension' in d for d in diagnoses)
        
        if experience == "Beginner":
            return self._beginner_actions(is_cardiac, is_respiratory, is_shock, risk_level)
        elif experience == "Intermediate":
            return self._intermediate_actions(is_cardiac, is_respiratory, is_shock, risk_level)
        else:
            return self._expert_actions(is_cardiac, is_respiratory, is_shock, risk_level)
    
    def _beginner_actions(self, cardiac, respiratory, shock, risk):
        """Detailed step-by-step for beginners"""
        actions = []
        
        if risk in ['Critical', 'High']:
            actions.append("### IMMEDIATE ACTIONS (Do these NOW):\n")
            actions.append("1. **Call for help** - Alert senior clinician immediately")
            actions.append("2. **ABCs** - Check Airway, Breathing, Circulation")
            actions.append("3. **Monitor** - Attach continuous cardiac monitor and pulse oximeter")
            actions.append("4. **IV Access** - Establish at least one large-bore IV (18G or larger)")
            actions.append("   - *Why: Needed for medications and fluids*\n")
        
        if cardiac:
            actions.append("### CARDIAC PROTOCOL:\n")
            actions.append("1. **12-lead ECG** - Obtain within 10 minutes")
            actions.append("   - *Why: Confirms STEMI diagnosis and guides treatment*")
            actions.append("2. **Aspirin 325mg** - Chew, don't swallow")
            actions.append("   - *Why: Prevents clot from getting bigger*")
            actions.append("3. **Oxygen** - Only if SpO2 < 94%")
            actions.append("   - *Why: Too much oxygen can be harmful*")
            actions.append("4. **Nitroglycerin** - 0.4mg sublingual if SBP > 90")
            actions.append("   - *Why: Reduces chest pain and cardiac workload*")
            actions.append("5. **Pain control** - Morphine 2-4mg IV if needed")
            actions.append("6. **Alert cath lab** - Time is muscle!\n")
        
        if respiratory:
            actions.append("### RESPIRATORY SUPPORT:\n")
            actions.append("1. **Position patient upright** - Helps breathing")
            actions.append("2. **Oxygen therapy** - Target SpO2 > 94%")
            actions.append("3. **Consider bronchodilators** - If wheezing present")
            actions.append("4. **Prepare for intubation** - If worsening\n")
        
        if shock:
            actions.append("### SHOCK MANAGEMENT:\n")
            actions.append("1. **Fluid bolus** - 500mL normal saline rapid")
            actions.append("   - *Why: Increases blood pressure*")
            actions.append("2. **Identify cause** - Bleeding? Sepsis? Cardiac?")
            actions.append("3. **Reassess** - Check BP after each bolus")
            actions.append("4. **Consider vasopressors** - If fluids don't work\n")
        
        return "\n".join(actions)
    
    def _intermediate_actions(self, cardiac, respiratory, shock, risk):
        """Concise actions for intermediate level"""
        actions = []
        
        if risk in ['Critical', 'High']:
            actions.append("**Immediate:**")
            actions.append("- Activate emergency response")
            actions.append("- Continuous monitoring")
            actions.append("- Large-bore IV access x2\n")
        
        if cardiac:
            actions.append("**STEMI Protocol:**")
            actions.append("- 12-lead ECG < 10 min")
            actions.append("- ASA 325mg, NTG 0.4mg SL (if SBP>90)")
            actions.append("- Antiplatelet: Clopidogrel 600mg or Ticagrelor 180mg")
            actions.append("- Anticoagulation: Heparin bolus")
            actions.append("- Activate cath lab (door-to-balloon < 90 min)\n")
        
        if respiratory:
            actions.append("**Respiratory:**")
            actions.append("- High-flow O2, target SpO2 > 94%")
            actions.append("- Bronchodilators if indicated")
            actions.append("- Consider CPAP/BiPAP")
            actions.append("- Intubation criteria: RR>35, SpO2<90%, altered mental status\n")
        
        if shock:
            actions.append("**Shock:**")
            actions.append("- Fluid resuscitation: 30mL/kg crystalloid")
            actions.append("- Identify etiology (hemorrhagic, septic, cardiogenic)")
            actions.append("- Vasopressors if MAP < 65 after fluids")
            actions.append("- Lactate, blood cultures if sepsis suspected\n")
        
        return "\n".join(actions)
    
    def _expert_actions(self, cardiac, respiratory, shock, risk):
        """Checklist for experts"""
        actions = []
        
        if cardiac:
            actions.append("**STEMI Checklist:**")
            actions.append("☐ ECG < 10 min | ☐ ASA 325mg | ☐ Dual antiplatelet")
            actions.append("☐ Anticoagulation | ☐ Cath lab activated | ☐ D2B < 90 min")
            actions.append("☐ Contraindications checked | ☐ Cardiogenic shock protocol if needed\n")
        
        if respiratory:
            actions.append("**Respiratory Failure:**")
            actions.append("☐ ABG | ☐ CXR | ☐ High-flow O2 or NIV")
            actions.append("☐ Intubation kit ready | ☐ Vent settings prepared\n")
        
        if shock:
            actions.append("**Shock Protocol:**")
            actions.append("☐ 30mL/kg bolus | ☐ Lactate | ☐ Cultures if septic")
            actions.append("☐ Pressors if refractory | ☐ Central line | ☐ A-line")
            actions.append("☐ Echo if cardiogenic | ☐ Transfuse if hemorrhagic\n")
        
        if risk == 'Critical':
            actions.append("**Critical Care:**")
            actions.append("☐ ICU bed | ☐ Specialist consult | ☐ Family notification\n")
        
        return "\n".join(actions)
    
    def _generate_low_resource_actions(self, result, experience):
        """Generate actions for low resource mode"""
        risk = result['risk_level']
        
        actions = []
        
        if experience == "Beginner":
            actions.append("### PRIORITY ACTIONS:\n")
            if risk in ['Critical', 'High']:
                actions.append("1. **Get help immediately** - This patient needs urgent care")
                actions.append("2. **Keep airway open** - Position patient appropriately")
                actions.append("3. **Give oxygen** - If available")
                actions.append("4. **Start IV fluids** - If patient looks dehydrated or in shock")
                actions.append("5. **Arrange transfer** - To higher level facility\n")
            
            actions.append("### WHAT TO WATCH FOR:\n")
            actions.append("- Getting more drowsy or confused")
            actions.append("- Breathing faster or struggling to breathe")
            actions.append("- Skin getting cold or clammy")
            actions.append("- Unable to drink or keep fluids down\n")
        
        elif experience == "Intermediate":
            actions.append("**Immediate Management:**\n")
            if risk in ['Critical', 'High']:
                actions.append("- Stabilize ABCs")
                actions.append("- IV access + fluids if indicated")
                actions.append("- Oxygen if available")
                actions.append("- Treat reversible causes (hypoglycemia, fever)")
                actions.append("- Arrange urgent transfer\n")
            
            actions.append("**Monitoring:**")
            actions.append("- Vital signs q15-30min")
            actions.append("- Mental status")
            actions.append("- Urine output if possible\n")
        
        else:  # Expert
            actions.append("**Stabilization Checklist:**\n")
            actions.append("☐ ABCs secured | ☐ IV access | ☐ Fluids/meds as needed")
            actions.append("☐ Reversible causes addressed | ☐ Transfer arranged")
            actions.append("☐ Documentation complete | ☐ Handover prepared\n")
        
        return "\n".join(actions)
