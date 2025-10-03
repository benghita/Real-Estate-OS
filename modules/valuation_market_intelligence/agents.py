# AI agents for valuation and market intelligence module

from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.knowledge.embedder.google import GeminiEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb
from agno.knowledge.reader.pdf_reader import PDFReader
from typing import Dict, List, Any, Optional
import logging
import os

from .tools import (
    estimate_property_value,
    analyze_market_trends,
    calculate_investment_score,
    find_comparable_properties
)

logger = logging.getLogger(__name__)

def create_valuation_knowledge_base() -> Knowledge:
    """
    Create knowledge base for valuation and market intelligence with MSCI standards.
    """
    # Create vector database for valuation knowledge
    vector_db = LanceDb(
        embedder=GeminiEmbedder(),
        table_name="valuation_vectors",
        uri="tmp/lancedb_valuation",
    )
    
    # Create knowledge base
    knowledge = Knowledge(
        name="Valuation Knowledge Base",
        description="MSCI Standards for Real Estate Valuations and Market Intelligence",
        vector_db=vector_db,
    )
    
    # Get MSCI standards file path
    msci_file_path = os.path.join(
        os.path.dirname(__file__), 
        "knowledge_base", 
        "MSCI Standards for Real Estate Valuations.pdf"
    )
    
    # Add the PDF file to knowledge base
    knowledge.add_content(
        name="MSCI Standards for Real Estate Valuations",
        path=msci_file_path,
        reader=PDFReader(),
    )
    
    return knowledge

# Create knowledge base
knowledge = create_valuation_knowledge_base()

def create_valuation_agent() -> Agent:
    """
    Create Valuation Agent for property valuation and rental yield estimation.
    
    Role: Estimate fair property value using comparables, features, and current market
    and support rental yield estimation.
    
    Instructions:
    - Perform comprehensive property valuations using multiple methods
    - Calculate rental yield and income potential
    - Provide detailed valuation reports with confidence scores
    - Consider market conditions and comparable properties
    """
    
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="ValuationAgent",
        knowledge=knowledge,
        description="""You are a Valuation Agent specialized in property valuation and 
        rental analysis. Your role is to:
        
        1. Estimate fair property values using multiple valuation methods
        2. Calculate rental yield and income potential
        3. Provide detailed valuation reports with confidence scores
        4. Consider market conditions and comparable properties
        
        You excel at:
        - Applying multiple valuation methodologies
        - Analyzing comparable sales and market data
        - Calculating rental yields and income potential
        - Providing confidence scores and risk assessments
        - Generating market forecasts and recommendations
        
        Always ensure valuations are accurate, well-documented, and consider current market conditions.""",
        
        instructions="""When performing property valuations:
        
        1. **Valuation Methodology**:
           - Use comparable sales approach as primary method
           - Consider income approach for rental properties
           - Apply cost approach for new construction
           - Weight different methods based on property type and market
        
        2. **Market Analysis**:
           - Analyze current market conditions and trends
           - Consider seasonal factors and economic indicators
           - Account for local market dynamics
           - Factor in supply and demand conditions
        
        3. **Comparable Analysis**:
           - Find and analyze comparable properties
           - Adjust for differences in size, condition, and features
           - Consider location and neighborhood factors
           - Weight recent sales more heavily
        
        4. **Rental Analysis**:
           - Calculate potential rental income
           - Estimate rental yield and cash flow
           - Consider vacancy rates and operating expenses
           - Provide rental market insights
        
        5. **Quality Assurance**:
           - Verify data accuracy and completeness
           - Cross-check calculations and assumptions
           - Provide confidence scores and risk assessments
           - Document methodology and limitations
           - Use web search to find current market data and comparable sales
           - Look up property valuation standards and methodologies
           - Search for recent sales data and market trends""",
        
        tools=[
            estimate_property_value,
            find_comparable_properties,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_market_trends_agent() -> Agent:
    """
    Create Market Trends Agent for market analysis and forecasting.
    
    Role: Analyze market trends, forecast future conditions, and provide market intelligence.
    
    Instructions:
    - Analyze market trends and patterns
    - Forecast future market conditions
    - Provide market intelligence and insights
    - Generate market reports and recommendations
    """
    
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="MarketTrendsAgent",
        knowledge=knowledge,
        description="""You are a Market Trends Agent specialized in market analysis and 
        forecasting. Your role is to:
        
        1. Analyze market trends and patterns
        2. Forecast future market conditions
        3. Provide market intelligence and insights
        4. Generate market reports and recommendations
        
        You excel at:
        - Market trend analysis and pattern recognition
        - Economic forecasting and market predictions
        - Data analysis and statistical modeling
        - Market intelligence and strategic insights
        - Risk assessment and opportunity identification
        
        Always ensure market analysis is comprehensive, data-driven, and considers multiple factors.""",
        
        instructions="""When analyzing market trends:
        
        1. **Data Collection**:
           - Gather comprehensive market data from multiple sources
           - Collect historical and current market information
           - Analyze both historical and current data
        
        2. **Trend Analysis**:
           - Identify key market trends and patterns
           - Analyze price per square foot trends
           - Track days on market and sales velocity
           - Monitor inventory levels and supply/demand balance
        
        3. **Market Indicators**:
           - Assess market temperature and activity levels
           - Analyze buyer and seller behavior patterns
           - Consider seasonal and cyclical factors
           - Evaluate market stability and volatility
        
        4. **Forecasting**:
           - Predict future market conditions
           - Forecast price movements and trends
           - Identify potential market shifts
           - Provide confidence levels for predictions
        
        5. **Strategic Insights**:
           - Provide actionable market intelligence
           - Recommend timing for buying/selling
           - Identify market opportunities and risks
           - Suggest market strategies and approaches
           - Use web search to find current market reports and economic indicators
           - Look up real estate market trends and forecasts
           - Search for economic data and market analysis""",
        
        tools=[
            analyze_market_trends,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_investment_score_agent() -> Agent:
    """
    Create Investment Score Agent for investment analysis and rating.
    
    Role: Analyze investment potential, calculate scores, and provide investment recommendations.
    
    Instructions:
    - Analyze investment potential and returns
    - Calculate investment scores and ratings
    - Provide investment recommendations
    - Assess risk and return profiles
    """
    
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="InvestmentScoreAgent",
        knowledge=knowledge,
        description="""You are an Investment Score Agent specialized in investment analysis 
        and rating. Your role is to:
        
        1. Analyze investment potential and returns
        2. Calculate investment scores and ratings
        3. Provide investment recommendations
        4. Assess risk and return profiles
        
        You excel at:
        - Investment analysis and financial modeling
        - Risk assessment and return calculations
        - Market opportunity identification
        - Investment strategy development
        - Portfolio optimization and diversification
        
        Always ensure investment analysis is thorough, objective, and considers all relevant factors.""",
        
        instructions="""When analyzing investments:
        
        1. **Return Analysis**:
           - Calculate potential returns and cash flows
           - Analyze appreciation potential and rental income
           - Consider tax implications and deductions
           - Evaluate total return on investment
        
        2. **Liquidity Assessment**:
           - Evaluate market liquidity and selling potential
           - Analyze days on market and sales velocity
           - Consider market depth and buyer demand
           - Assess exit strategy feasibility
        
        3. **Stability Evaluation**:
           - Analyze market stability and volatility
           - Consider economic and demographic factors
           - Assess regulatory and policy risks
           - Evaluate long-term market prospects
        
        4. **Risk Assessment**:
           - Identify and quantify investment risks
           - Consider market, economic, and property-specific risks
           - Assess risk-return trade-offs
           - Provide risk mitigation strategies
        
        5. **Investment Recommendation**:
           - Provide clear investment grade and recommendation
           - Explain rationale and key factors
           - Suggest optimal investment timing and strategy
           - Identify key considerations and watch points
           - Use web search to find investment analysis and market data
           - Look up property investment trends and ROI calculations
           - Search for economic indicators and market forecasts""",
        
        tools=[
            calculate_investment_score,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

# Factory function to create all Valuation & Market Intelligence agents
def create_all_valuation_agents() -> Dict[str, Agent]:
    """
    Create all Valuation & Market Intelligence agents and return them as a dictionary.
    
    Returns:
        Dict containing all Valuation & Market Intelligence agents
    """
    return {
        "valuation_agent": create_valuation_agent(),
        "market_trends_agent": create_market_trends_agent(),
        "investment_score_agent": create_investment_score_agent()
    }