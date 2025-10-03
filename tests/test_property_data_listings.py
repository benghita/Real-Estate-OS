# Tests for property data listings module

import sys
import os

# Add the project root to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import setup_gemini_environment

# Set up API key
setup_gemini_environment()

from modules.property_data_listings.agents import (
    create_data_ingestion_agent,
    create_property_validator_agent,
    create_enrichment_agent,
    create_all_property_data_agents
)

class TestPropertyDataAgents:
    """Test Property Data agents with simple use cases."""
    
    def test_data_ingestion_agent(self):
        """Test Data Ingestion Agent with a simple use case."""
        print("\n📥 Testing Data Ingestion Agent...")
        agent = create_data_ingestion_agent()
        
        # Simple use case: Import property data
        response = agent.print_response("Import property data from a CSV file containing 3 houses in San Francisco")
        #print(f"Agent Response: {response.content}")
        print("✅ Data Ingestion Agent test completed\n")
    
    def test_property_validator_agent(self):
        """Test Property Validator Agent with a simple use case."""
        print("\n✅ Testing Property Validator Agent...")
        agent = create_property_validator_agent()
        
        # Simple use case: Validate property data
        response = agent.print_response("Validate property data for a house at 123 Main St with 3 bedrooms, 2 bathrooms, price $500k")
        #print(f"Agent Response: {response.content}")
        print("✅ Property Validator Agent test completed\n")
    
    def test_enrichment_agent(self):
        """Test Enrichment Agent with a simple use case."""
        print("\n🔍 Testing Enrichment Agent...")
        agent = create_enrichment_agent()
        
        # Simple use case: Enrich property data
        response = agent.print_response("Enrich property data for a house at 456 Oak Avenue with location data, amenities, and school information")
        #print(f"Agent Response: {response.content}")
        print("✅ Enrichment Agent test completed\n")
    
    def test_all_property_data_agents(self):
        """Test all Property Data agents together."""
        print("\n🏠 Testing All Property Data Agents...")
        agents = create_all_property_data_agents()
        
        for agent_name, agent in agents.items():
            print(f"\n--- Testing {agent_name} ---")
            response = agent.print_response("Help me process property data")
            #print(f"Response: {response.content}")
        
        print("✅ All Property Data Agents test completed\n")

def run_tests():
    """Run all tests manually."""
    print("🧪 Running Property Data Agent Tests...")
    print("=" * 60)
    
    test_instance = TestPropertyDataAgents()
    
    # Run all test methods
    test_methods = [method for method in dir(test_instance) if method.startswith('test_')]
    
    for test_method in test_methods:
        print(f"\n📋 Running {test_method}...")
        test_func = getattr(test_instance, test_method)
        
        try:
            test_func()
            print(f"✅ {test_method} completed successfully")
        except Exception as e:
            print(f"❌ {test_method} failed: {str(e)}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("🎉 Property Data Agent tests completed!")

if __name__ == "__main__":
    run_tests()
