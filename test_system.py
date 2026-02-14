"""Quick system test to verify all components work"""

from triage_engine import TriageEngine
from mass_casualty import MassCasualtyEngine
from fortress_mode import FortressMode
from action_generator import ActionGenerator

def test_high_resource():
    """Test high resource mode"""
    print("Testing High Resource Mode...")
    engine = TriageEngine()
    
    patient = {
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
    
    result = engine.assess_high_resource(patient, fortress_mode=False)
    assert result['risk_level'] in ['Critical', 'High', 'Medium', 'Low']
    assert 'STEMI' in str(result['diagnoses'])
    print(f"✓ Risk Level: {result['risk_level']}")
    print(f"✓ Diagnoses: {result['diagnoses']}")
    print()

def test_low_resource():
    """Test low resource mode"""
    print("Testing Low Resource Mode...")
    engine = TriageEngine()
    
    patient = {
        'age': 3,
        'chief_complaint': 'Fever',
        'conscious': 'Altered',
        'looks_sick': True,
        'rr': 45,
        'can_drink': False,
        'vomiting': True
    }
    
    result = engine.assess_low_resource(patient, fortress_mode=False)
    assert result['risk_level'] in ['Critical', 'High', 'Medium', 'Low']
    assert len(result['red_flags']) > 0
    print(f"✓ Risk Level: {result['risk_level']}")
    print(f"✓ Red Flags: {len(result['red_flags'])}")
    print()

def test_mass_casualty():
    """Test mass casualty mode"""
    print("Testing Mass Casualty Mode...")
    engine = MassCasualtyEngine()
    
    patients = engine.generate_patients(20, "Balanced")
    assert len(patients) == 20
    print(f"✓ Generated {len(patients)} patients")
    
    results = engine.calculate_survival_delta(patients, fortress_mode=False)
    assert results['total_patients'] == 20
    assert results['lives_saved_optimized'] > 0
    print(f"✓ Lives saved (optimized): {results['lives_saved_optimized']}")
    print(f"✓ Lives saved (baseline): {results['lives_saved_baseline']}")
    print(f"✓ Additional lives: {results['lives_saved_optimized'] - results['lives_saved_baseline']:.1f}")
    print()

def test_fortress_mode():
    """Test fortress mode"""
    print("Testing Fortress Mode...")
    fortress = FortressMode()
    
    status = fortress.activate()
    assert status['status'] == 'active'
    print("✓ Fortress mode activated")
    
    status = fortress.deactivate()
    assert status['status'] == 'inactive'
    print("✓ Fortress mode deactivated")
    print()

def test_action_generator():
    """Test action generator"""
    print("Testing Action Generator...")
    gen = ActionGenerator()
    
    result = {
        'risk_level': 'Critical',
        'diagnoses': ['STEMI']
    }
    
    for level in ['Beginner', 'Intermediate', 'Expert']:
        actions = gen.generate_actions(result, level)
        assert len(actions) > 0
        print(f"✓ Generated {level} actions ({len(actions)} chars)")
    print()

def test_fortress_fallback():
    """Test fortress mode fallback"""
    print("Testing Fortress Fallback...")
    engine = TriageEngine()
    
    patient = {
        'age': 58,
        'gender': 'Male',
        'chest_pain': True,
        'sob': True,
        'sbp': 85,
        'dbp': 60,
        'hr': 120,
        'rr': 28,
        'spo2': 88,
        'temp': 37.2,
        'sweating': True,
        'conscious': False
    }
    
    # Normal mode
    result_normal = engine.assess_high_resource(patient, fortress_mode=False)
    
    # Fortress mode
    result_fortress = engine.assess_high_resource(patient, fortress_mode=True)
    
    assert result_fortress['risk_level'] in ['Critical', 'High']
    print(f"✓ Normal mode score: {result_normal['risk_score']}")
    print(f"✓ Fortress mode score: {result_fortress['risk_score']}")
    print()

if __name__ == "__main__":
    print("=" * 50)
    print("Universal Triage Protocol - System Test")
    print("=" * 50)
    print()
    
    try:
        test_high_resource()
        test_low_resource()
        test_mass_casualty()
        test_fortress_mode()
        test_action_generator()
        test_fortress_fallback()
        
        print("=" * 50)
        print("✅ ALL TESTS PASSED")
        print("=" * 50)
        print()
        print("System is ready for demo!")
        print("Run: streamlit run app.py")
        
    except Exception as e:
        print(f"❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
