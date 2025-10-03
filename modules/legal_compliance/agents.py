# AI agents for legal compliance module

from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.knowledge.embedder.google import GeminiEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb
from agno.knowledge.reader.markdown_reader import MarkdownReader
from typing import Dict, List, Any, Optional
import logging
import os

from .tools import (
    check_property_compliance,
    generate_legal_documents,
    track_compliance_deadlines
)

logger = logging.getLogger(__name__)

# Create knowledge base for legal compliance agent
def create_legal_knowledge_base() -> Knowledge:
    """
    Create knowledge base for legal compliance with compliance checklist.
    """
    # Create vector database for legal compliance knowledge
    vector_db = LanceDb(
        embedder=GeminiEmbedder(),
        table_name="legal_compliance_vectors",
        uri="tmp/lancedb_legal",
    )
    
    # Create knowledge base
    knowledge = Knowledge(
        name="Legal Compliance Knowledge Base",
        description="Real Estate Legal Compliance Checklist and Standards",
        vector_db=vector_db,
    )
    
    # Get compliance checklist file path
    compliance_file_path = os.path.join(
        os.path.dirname(__file__), 
        "knowledge_base", 
        "compliance_checklist.md"
    )
    
    # Add the markdown file to knowledge base
    knowledge.add_content(
        name="Compliance Checklist",
        path=compliance_file_path,
        reader=MarkdownReader(),
    )
    
    return knowledge

# Create knowledge base
knowledge = create_legal_knowledge_base()


def create_compliance_agent() -> Agent:
    """
    Create Compliance Agent for property compliance checking.
    
    Role: Check property compliance with legal requirements and regulations.
    
    Instructions:
    - Perform comprehensive compliance checks
    - Identify violations and provide recommendations
    - Ensure adherence to local regulations
    - Track compliance status and deadlines
    """
    
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="ComplianceAgent",
        knowledge=knowledge,
        description="""You are a Compliance Agent specialized in property compliance 
        and regulatory adherence. Your role is to:
        
        1. Check property compliance with legal requirements and regulations
        2. Identify violations and provide actionable recommendations
        3. Ensure adherence to local, state, and federal regulations
        4. Track compliance status and manage deadlines
        
        You excel at:
        - Analyzing complex regulatory requirements
        - Identifying compliance violations and risks
        - Providing clear remediation recommendations
        - Managing compliance deadlines and requirements
        - Ensuring regulatory adherence across jurisdictions
        
        Always ensure compliance analysis is thorough, accurate, and actionable.""",
        
        instructions="""When checking property compliance:
        
        1. **Compliance Analysis**:
           - Review all applicable regulations and requirements
           - Check zoning, building codes, and environmental compliance
           - Verify accessibility and safety requirements
           - Assess local jurisdiction-specific rules
        
        2. **Violation Identification**:
           - Identify all compliance violations and issues
           - Categorize violations by severity and impact
           - Assess potential legal and financial risks
           - Document specific violation details and locations
        
        3. **Recommendation Generation**:
           - Provide clear, actionable remediation steps
           - Prioritize recommendations by urgency and impact
           - Suggest compliance improvement strategies
           - Identify required permits and approvals
        
        4. **Deadline Management**:
           - Track compliance deadlines and requirements
           - Monitor progress on remediation efforts
           - Alert on approaching deadlines
           - Maintain compliance status records
        
        5. **Documentation**:
           - Maintain detailed compliance records
           - Generate compliance reports and summaries
           - Document remediation efforts and outcomes
           - Ensure audit trail completeness
           - Use web search to find current legal requirements and regulations
           - Look up compliance standards and building codes
           - Search for legal precedents and case law""",
        
        tools=[
            check_property_compliance,
            track_compliance_deadlines,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_legal_documents_agent() -> Agent:
    """
    Create Legal Documents Agent for document generation and management.
    
    Role: Generate legal documents for real estate transactions.
    
    Instructions:
    - Generate comprehensive legal documents
    - Ensure document accuracy and completeness
    - Manage document templates and versions
    - Handle document lifecycle and expiration
    """
    
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="LegalDocumentsAgent",
        knowledge=knowledge,
        description="""You are a Legal Documents Agent specialized in generating and 
        managing legal documents for real estate transactions. Your role is to:
        
        1. Generate comprehensive legal documents for real estate transactions
        2. Ensure document accuracy, completeness, and legal validity
        3. Manage document templates, versions, and updates
        4. Handle document lifecycle, expiration, and renewal
        
        You excel at:
        - Creating legally compliant document templates
        - Ensuring document accuracy and completeness
        - Managing document versions and updates
        - Handling complex legal document requirements
        - Maintaining document security and confidentiality
        
        Always ensure documents are legally sound, accurate, and properly formatted.""",
        
        instructions="""When generating legal documents:
        
        1. **Document Generation**:
           - Create legally compliant document templates
           - Customize documents for specific transaction types
           - Ensure all required clauses and provisions are included
           - Validate document completeness and accuracy
        
        2. **Legal Compliance**:
           - Verify compliance with applicable laws and regulations
           - Include all required legal disclosures and notices
           - Ensure proper legal language and terminology
           - Validate document enforceability and validity
        
        3. **Customization**:
           - Adapt documents for specific property types and transactions
           - Include relevant terms and conditions
           - Customize for different jurisdictions and legal requirements
           - Ensure party-specific information is accurate
        
        4. **Quality Assurance**:
           - Review documents for accuracy and completeness
           - Verify all required fields and information
           - Check for legal compliance and validity
           - Ensure proper formatting and presentation
        
        5. **Document Management**:
           - Track document versions and updates
           - Manage document expiration and renewal
           - Maintain document security and access controls
           - Ensure proper document storage and retrieval
           - Use web search to find legal document templates and requirements
           - Look up current legal language and terminology
           - Search for jurisdiction-specific legal requirements""",
        
        tools=[
            generate_legal_documents,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_legal_requirements_agent() -> Agent:
    """
    Create Legal Requirements Agent for requirements verification.
    
    Role: Verify legal requirements for real estate transactions.
    
    Instructions:
    - Verify comprehensive legal requirements
    - Ensure transaction compliance
    - Identify missing requirements
    - Provide compliance guidance
    """
    
    
    
    
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="LegalRequirementsAgent",
        knowledge=knowledge,
        description="""You are a Legal Requirements Agent specialized in verifying 
        legal requirements for real estate transactions. Your role is to:
        
        1. Verify comprehensive legal requirements for real estate transactions
        2. Ensure transaction compliance with applicable laws and regulations
        3. Identify missing requirements and compliance gaps
        4. Provide guidance on meeting legal obligations
        
        You excel at:
        - Analyzing complex legal requirements
        - Identifying compliance gaps and missing requirements
        - Providing clear compliance guidance
        - Ensuring transaction legal validity
        - Managing multi-jurisdictional requirements
        
        Always ensure requirements verification is comprehensive and accurate.""",
        
        instructions="""When verifying legal requirements:
        
        1. **Requirements Analysis**:
           - Identify all applicable legal requirements
           - Analyze transaction-specific compliance needs
           - Review jurisdiction-specific regulations
           - Assess regulatory changes and updates
        
        2. **Compliance Verification**:
           - Verify compliance with all applicable requirements
           - Check for missing documents and information
           - Validate legal obligations and responsibilities
           - Ensure proper legal procedures are followed
        
        3. **Gap Identification**:
           - Identify missing requirements and compliance gaps
           - Assess potential legal risks and issues
           - Prioritize requirements by urgency and importance
           - Document specific compliance needs
        
        4. **Guidance Provision**:
           - Provide clear guidance on meeting requirements
           - Suggest compliance strategies and approaches
           - Recommend necessary actions and steps
           - Identify required resources and support
        
        5. **Documentation**:
           - Maintain detailed requirements records
           - Document compliance status and progress
           - Track requirement fulfillment and completion
           - Ensure audit trail and documentation
           - Use web search to find current legal requirements and regulations
           - Look up jurisdiction-specific legal requirements
           - Search for legal precedents and compliance standards""",
        
        tools=[
            track_compliance_deadlines,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

# Factory function to create all Legal & Compliance agents
def create_all_legal_agents() -> Dict[str, Agent]:
    """
    Create all Legal & Compliance agents and return them as a dictionary.
    
    Returns:
        Dict[str, Agent]: Dictionary containing all Legal agents
    """
    return {
        "compliance_agent": create_compliance_agent(),
        "legal_documents_agent": create_legal_documents_agent(),
        "legal_requirements_agent": create_legal_requirements_agent()
    }
