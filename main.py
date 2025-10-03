# Real Estate OS - Main Entry Point

import os
import sys
from config import setup_gemini_environment

def main():
    """
    Main entry point for the Real Estate OS.
    Sets up the Gemini API key and demonstrates agent usage.
    """
    try:
        # Set up the Gemini environment
        print("🔧 Setting up Gemini API environment...")
        api_key = setup_gemini_environment()
        print(f"✅ Gemini API key loaded successfully")
        
        # Import and test agents
        print("\n🤖 Testing Real Estate OS Agents...")
        
        # Test Client CRM agents
        from modules.client_crm.agents import create_all_crm_agents
        crm_agents = create_all_crm_agents()
        print(f"✅ Client CRM: {len(crm_agents)} agents loaded")
        
        # Test Property Data agents
        from modules.property_data_listings.agents import create_all_property_data_agents
        property_agents = create_all_property_data_agents()
        print(f"✅ Property Data: {len(property_agents)} agents loaded")
        
        # Test Valuation agents
        from modules.valuation_market_intelligence.agents import create_all_valuation_agents
        valuation_agents = create_all_valuation_agents()
        print(f"✅ Valuation: {len(valuation_agents)} agents loaded")
        
        # Test Legal agents
        from modules.legal_compliance.agents import create_all_legal_agents
        legal_agents = create_all_legal_agents()
        print(f"✅ Legal & Compliance: {len(legal_agents)} agents loaded")
        
        # Test Marketing agents
        from modules.marketing_media.agents import create_all_marketing_agents
        marketing_agents = create_all_marketing_agents()
        print(f"✅ Marketing & Media: {len(marketing_agents)} agents loaded")
        
        # Test Transaction agents
        from modules.transaction_workflow.agents import create_all_transaction_agents
        transaction_agents = create_all_transaction_agents()
        print(f"✅ Transaction Workflow: {len(transaction_agents)} agents loaded")
        
        total_agents = len(crm_agents) + len(property_agents) + len(valuation_agents) + len(legal_agents) + len(marketing_agents) + len(transaction_agents)
        
        print(f"\n🎉 Real Estate OS initialized successfully!")
        print(f"📊 Total agents loaded: {total_agents}")
        print(f"🏗️ Modules: 6")
        print(f"🤖 AI Model: Gemini 2.0 Flash")
        
        return True
        
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("\n📝 To fix this:")
        print("1. Create a .env file in the project root")
        print("2. Add your Gemini API key: GOOGLE_API_KEY=your_api_key_here")
        print("3. Or set the environment variable: export GOOGLE_API_KEY=your_api_key_here")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
