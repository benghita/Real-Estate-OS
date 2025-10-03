# Tests for marketing and media module

import sys
import os

# Add the parent directory to the path so we can import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import setup_gemini_environment

# Set up API key
setup_gemini_environment()

from modules.marketing_media.agents import (
    create_listing_agent,
    create_content_agent,
    create_campaign_agent,
    create_all_marketing_agents
)

class TestMarketingAgents:
    """Test Marketing agents with simple use cases."""
    
    def test_listing_agent(self):
        """Test Listing Agent with a simple use case."""
        print("\n📝 Testing Listing Agent...")
        agent = create_listing_agent()
        
        # Simple use case: Create property listing
        response = agent.print_response("Create a property listing for a 3-bedroom house at 123 Main St, San Francisco, CA, priced at $800k")
        #print(f"Agent Response: {response.content}")
        print("✅ Listing Agent test completed\n")
    
    def test_content_agent(self):
        """Test Content Agent with a simple use case."""
        print("\n✍️ Testing Content Agent...")
        agent = create_content_agent()
        
        # Simple use case: Generate marketing content
        response = agent.print_response("Generate marketing content for a luxury house in San Francisco with a professional tone")
        #print(f"Agent Response: {response.content}")
        print("✅ Content Agent test completed\n")
    
    def test_campaign_agent(self):
        """Test Campaign Agent with a simple use case."""
        print("\n📢 Testing Campaign Agent...")
        agent = create_campaign_agent()
        
        # Simple use case: Create marketing campaign
        response = agent.print_response("Create a marketing campaign for a house launch with $2000 budget for 30 days")
        #print(f"Agent Response: {response.content}")
        print("✅ Campaign Agent test completed\n")
    
    def test_all_marketing_agents(self):
        """Test all Marketing agents together."""
        print("\n📈 Testing All Marketing Agents...")
        agents = create_all_marketing_agents()
        
        for agent_name, agent in agents.items():
            print(f"\n--- Testing {agent_name} ---")
            response = agent.print_response("Help me with property marketing and advertising")
            #print(f"Response: {response.content}")
        
        print("✅ All Marketing Agents test completed\n")

def run_tests():
    """Run all tests manually."""
    print("🧪 Running Marketing Agent Tests...")
    print("=" * 60)
    
    test_instance = TestMarketingAgents()
    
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
    print("🎉 Marketing Agent tests completed!")

if __name__ == "__main__":
    run_tests()
