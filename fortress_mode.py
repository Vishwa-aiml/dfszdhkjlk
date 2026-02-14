class FortressMode:
    """Fortress mode fallback logic"""
    
    def __init__(self):
        self.active = False
    
    def activate(self):
        """Activate fortress mode"""
        self.active = True
        return {
            'status': 'active',
            'message': 'Fortress mode activated - using simplified vital-sign-only scoring',
            'features_disabled': [
                'Advanced ML predictions',
                'Complex pattern recognition',
                'Confidence scoring'
            ],
            'features_active': [
                'Basic vital sign assessment',
                'Rule-based scoring',
                'Core triage functionality'
            ]
        }
    
    def deactivate(self):
        """Deactivate fortress mode"""
        self.active = False
        return {
            'status': 'inactive',
            'message': 'Full AI capabilities restored'
        }
    
    def get_status(self):
        """Get current fortress mode status"""
        return {
            'active': self.active,
            'mode': 'Fortress' if self.active else 'Full AI'
        }
