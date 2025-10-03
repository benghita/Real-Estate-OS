# Tests for transaction workflow module

import sys
import os

# Add the parent directory to the path so we can import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import setup_gemini_environment

# Set up API key
setup_gemini_environment()

from modules.transaction_workflow.agents import (
    create_transaction_manager_agent,
    create_document_manager_agent,
    create_issue_resolver_agent,
    create_all_transaction_agents
)

class TestTransactionAgents:
    """Test Transaction agents with simple use cases."""
    
    def test_transaction_manager_agent(self):
        """Test Transaction Manager Agent with a simple use case."""
        print("\n📋 Testing Transaction Manager Agent...")
        agent = create_transaction_manager_agent()
        
        # Simple use case: Create transaction
        response = agent.print_response("Create a transaction for a house sale between John Doe (buyer) and Jane Smith (seller) for $500k")
        #print(f"Agent Response: {response.content}")
        print("✅ Transaction Manager Agent test completed\n")
    
    def test_document_manager_agent(self):
        """Test Document Manager Agent with a simple use case."""
        print("\n📄 Testing Document Manager Agent...")
        agent = create_document_manager_agent()
        
        # Simple use case: Manage transaction documents
        response = agent.print_response("Manage documents for transaction txn_123, add purchase agreement and property disclosure")
        #print(f"Agent Response: {response.content}")
        print("✅ Document Manager Agent test completed\n")
    
    def test_issue_resolver_agent(self):
        """Test Issue Resolver Agent with a simple use case."""
        print("\n🔧 Testing Issue Resolver Agent...")
        agent = create_issue_resolver_agent()
        
        # Simple use case: Handle transaction issues
        response = agent.print_response("Handle a financing issue for transaction txn_123 where loan approval is delayed")
        #print(f"Agent Response: {response.content}")
        print("✅ Issue Resolver Agent test completed\n")
    
    def test_all_transaction_agents(self):
        """Test all Transaction agents together."""
        print("\n🔄 Testing All Transaction Agents...")
        agents = create_all_transaction_agents()
        
        for agent_name, agent in agents.items():
            print(f"\n--- Testing {agent_name} ---")
            response = agent.print_response("Help me manage a real estate transaction")
            #print(f"Response: {response.content}")
        
        print("✅ All Transaction Agents test completed\n")

def run_tests():
    """Run all tests manually."""
    print("🧪 Running Transaction Agent Tests...")
    print("=" * 60)
    
    test_instance = TestTransactionAgents()
    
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
    print("🎉 Transaction Agent tests completed!")

if __name__ == "__main__":
    run_tests()
