# Tests for valuation and market intelligence module

import sys
import os

# Add the parent directory to the path so we can import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import setup_gemini_environment

# Set up API key
setup_gemini_environment()

from modules.valuation_market_intelligence.agents import (
    create_valuation_agent,
    create_market_trends_agent,
    create_investment_score_agent,
    create_all_valuation_agents
)

class TestValuationAgents:
    """Test Valuation agents with simple use cases."""
    
    def test_valuation_agent(self):
        """Test Valuation Agent with a simple use case."""
        print("\n💰 Testing Valuation Agent...")
        agent = create_valuation_agent()
        
        # Simple use case: Estimate property value
        response = agent.print_response("Estimate the value of a 3-bedroom house at 123 Main St, San Francisco, CA, built in 2010, 1500 sq ft")
        #print(f"Agent Response: {response.content}")
        print("✅ Valuation Agent test completed\n")
    
    def test_market_trends_agent(self):
        """Test Market Trends Agent with a simple use case."""
        print("\n📈 Testing Market Trends Agent...")
        agent = create_market_trends_agent()
        
        # Simple use case: Analyze market trends
        response = agent.print_response("Analyze market trends for houses in San Francisco over the last 12 months")
        #print(f"Agent Response: {response.content}")
        print("✅ Market Trends Agent test completed\n")
    
    def test_investment_score_agent(self):
        """Test Investment Score Agent with a simple use case."""
        print("\n📊 Testing Investment Score Agent...")
        agent = create_investment_score_agent()
        
        # Simple use case: Calculate investment score
        response = agent.print_response("Calculate investment score for a house worth $800k in San Francisco with good market trends")
        #print(f"Agent Response: {response.content}")
        print("✅ Investment Score Agent test completed\n")
    
    def test_all_valuation_agents(self):
        """Test all Valuation agents together."""
        print("\n🏠 Testing All Valuation Agents...")
        agents = create_all_valuation_agents()
        
        for agent_name, agent in agents.items():
            print(f"\n--- Testing {agent_name} ---")
            response = agent.print_response("Help me with property valuation and market analysis")
            #print(f"Response: {response.content}")
        
        print("✅ All Valuation Agents test completed\n")

def run_tests():
    """Run all tests manually."""
    print("🧪 Running Valuation Agent Tests...")
    print("=" * 60)
    
    test_instance = TestValuationAgents()
    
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
    print("🎉 Valuation Agent tests completed!")

if __name__ == "__main__":
    run_tests()
