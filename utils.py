"""Utility functions for UTP"""

def format_risk_banner(risk_level):
    """Format risk level with appropriate emoji"""
    banners = {
        'Critical': '🔴 CRITICAL',
        'High': '🟠 HIGH RISK',
        'Medium': '🟡 MEDIUM RISK',
        'Low': '🟢 LOW RISK'
    }
    return banners.get(risk_level, '⚪ UNKNOWN')

def get_demo_stemi_case():
    """Return demo STEMI case data"""
    return {
        'age': 58,
        'gender': 'Male',
        'chest_pain': True,
        'sob': True,
        'sbp': 105,
        'dbp': 70,
        'hr': 95,
        'rr': 22,
        'spo2': 96,
        'temp': 37.2,
        'sweating': True,
        'conscious': True
    }

def get_demo_low_resource_case():
    """Return demo low resource case"""
    return {
        'age': 3,
        'chief_complaint': 'Fever and not drinking',
        'conscious': 'Altered',
        'looks_sick': True,
        'rr': 45,
        'can_drink': False,
        'vomiting': True
    }

def calculate_confidence(risk_score, data_completeness):
    """Calculate confidence based on risk score and data quality"""
    base_confidence = 70
    
    # Higher risk scores generally have higher confidence
    risk_bonus = min(risk_score * 2, 20)
    
    # Data completeness affects confidence
    completeness_bonus = data_completeness * 10
    
    return min(base_confidence + risk_bonus + completeness_bonus, 99)
