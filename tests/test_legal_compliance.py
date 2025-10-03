# Tests for legal compliance module

import sys
import os

# Add the parent directory to the path so we can import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import setup_gemini_environment

# Set up API key
setup_gemini_environment()

from modules.legal_compliance.agents import (
    create_compliance_agent,
    create_legal_documents_agent,
    create_legal_requirements_agent,
    create_all_legal_agents
)

class TestLegalAgents:
    """Test Legal agents with simple use cases."""
    
    def test_compliance_agent(self):
        """Test Compliance Agent with a simple use case."""
        print("\n⚖️ Testing Compliance Agent...")
        agent = create_compliance_agent()
        
        # Simple use case: Check property compliance
        response = agent.print_response("Check compliance for a residential property at 123 Main St, San Francisco, CA, built in 2010")
        #print(f"Agent Response: {response.content}")
        print("✅ Compliance Agent test completed\n")
    
    def test_legal_documents_agent(self):
        """Test Legal Documents Agent with a simple use case."""
        print("\n📄 Testing Legal Documents Agent...")
        agent = create_legal_documents_agent()
        
        # Simple use case: Generate legal documents
        response = agent.print_response("Generate a purchase agreement for a house sale between John Doe (buyer) and Jane Smith (seller) for $500k")
        #print(f"Agent Response: {response.content}")
        print("✅ Legal Documents Agent test completed\n")
    
    def test_legal_requirements_agent(self):
        """Test Legal Requirements Agent with a simple use case."""
        print("\n📋 Testing Legal Requirements Agent...")
        agent = create_legal_requirements_agent()
        
        # Simple use case: Verify legal requirements
        response = agent.print_response("Verify legal requirements for a property sale transaction in California")
        #print(f"Agent Response: {response.content}")
        print("✅ Legal Requirements Agent test completed\n")
    
    def test_all_legal_agents(self):
        """Test all Legal agents together."""
        print("\n⚖️ Testing All Legal Agents...")
        agents = create_all_legal_agents()
        
        for agent_name, agent in agents.items():
            print(f"\n--- Testing {agent_name} ---")
            response = agent.print_response("Help me with legal compliance and document generation")
            #print(f"Response: {response.content}")
        
        print("✅ All Legal Agents test completed\n")

def run_tests():
    """Run all tests manually."""
    print("🧪 Running Legal Agent Tests...")
    print("=" * 60)
    
    test_instance = TestLegalAgents()
    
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
    print("🎉 Legal Agent tests completed!")

if __name__ == "__main__":
    run_tests()
