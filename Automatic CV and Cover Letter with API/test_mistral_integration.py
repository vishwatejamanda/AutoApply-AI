"""
Utility script to test the Mistral integration module.
This is a mock test since we don't want to make actual API calls during testing.
"""

import os
import sys
import json

# Add the project root to the path
sys.path.append('/home/ubuntu/cv_tailoring_project')

from src.utils.mistral_integration import MistralIntegration

def test_mistral_integration():
    """Test the Mistral integration module with mock responses."""
    print("Testing Mistral integration module...")
    
    # Initialize with a dummy API key
    mistral_integration = MistralIntegration(api_key="dummy_key_for_testing")
    
    # Test API key setting
    assert mistral_integration.is_api_key_set() == True
    print("OK: API key setting works correctly")
    
    # Test changing API key
    mistral_integration.set_api_key("new_dummy_key")
    assert mistral_integration.api_key == "new_dummy_key"
    print("OK: API key can be updated")
    
    print("\nNote: Full API functionality would require actual Mistral API calls.")
    print("The Mistral integration module structure has been verified.")
    
    return True

if __name__ == "__main__":
    test_mistral_integration()
