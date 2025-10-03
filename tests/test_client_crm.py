# Tests for client CRM module

import sys
import os

# Add the project root to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import setup_gemini_environment

# Set up API key
setup_gemini_environment()

from modules.client_crm.agents import (
    create_client_profile_agent,
    create_matchmaker_agent,
    create_appointment_agent,
    create_all_crm_agents
)

class TestCRMAgents:
    """Test CRM agents with simple use cases."""
    
    def test_client_profile_agent(self):
        """Test Client Profile Agent with a simple use case."""
        print("\n🏠 Testing Client Profile Agent...")
        agent = create_client_profile_agent()
        
        # Simple use case: Create a client profile
        response = agent.print_response("Create a client profile for John Doe, email john@example.com, looking for a house in San Francisco with budget $500k-$800k")
        #print(f"Agent Response: {response.content}")
        print("✅ Client Profile Agent test completed\n")
    
    def test_matchmaker_agent(self):
        """Test Matchmaker Agent with a simple use case."""
        print("\n🔍 Testing Matchmaker Agent...")
        agent = create_matchmaker_agent()
        
        # Simple use case: Find properties for a client
        response = agent.print_response("Find properties for client ID 'client_123' who wants a 3-bedroom house in downtown area")
        #print(f"Agent Response: {response.content}")
        print("✅ Matchmaker Agent test completed\n")
    
    def test_appointment_agent(self):
        """Test Appointment Agent with a simple use case."""
        print("\n📅 Testing Appointment Agent...")
        agent = create_appointment_agent()
        
        # Simple use case: Schedule appointment
        response = agent.print_response("Schedule a property viewing appointment for client ID 'client_123' for tomorrow at 2 PM")
        #print(f"Agent Response: {response.content}")
        print("✅ Appointment Agent test completed\n")
    
    def test_all_crm_agents(self):
        """Test all CRM agents together."""
        print("\n🤖 Testing All CRM Agents...")
        agents = create_all_crm_agents()
        
        for agent_name, agent in agents.items():
            print(f"\n--- Testing {agent_name} ---")
            response = agent.print_response("Help me with a real estate inquiry")
            #print(f"Response: {response.content}")
        
        print("✅ All CRM Agents test completed\n")

def run_tests():
    """Run all tests manually."""
    print("🧪 Running CRM Agent Tests...")
    print("=" * 60)
    
    test_instance = TestCRMAgents()
    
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
    print("🎉 CRM Agent tests completed!")

if __name__ == "__main__":
    run_tests()
