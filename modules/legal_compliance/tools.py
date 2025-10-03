# Custom tools for legal compliance agents

from agno.tools import tool
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlesearch import GoogleSearchTools
from typing import Dict, List, Any, Optional
import json
from datetime import datetime, timedelta
import logging
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from database.db_utils import db

logger = logging.getLogger(__name__)

@tool
def check_property_compliance(
    property_data: Dict[str, Any],
    compliance_requirements: List[str] = None,
    jurisdiction: str = "US"
) -> Dict[str, Any]:
    """
    Check property compliance with various regulations.
    
    Args:
        property_data: Property information
        compliance_requirements: List of compliance areas to check
        jurisdiction: Legal jurisdiction
    
    Returns:
        Dict containing compliance check results
    """
    try:
        property_id = property_data.get("id", "unknown")
        violations = []
        recommendations = []
        
        if compliance_requirements is None:
            compliance_requirements = ["zoning", "building_codes", "environmental", "accessibility"]
        
        # Zoning compliance check
        if "zoning" in compliance_requirements:
            property_type = property_data.get("property_type", "").lower()
            if property_type in ["residential", "house", "condo"]:
                # Check if property is in residential zone
                recommendations.append("Verify property is zoned for residential use")
            else:
                violations.append("Property type may not comply with zoning requirements")
        
        # Building codes compliance
        if "building_codes" in compliance_requirements:
            year_built = property_data.get("year_built", 0)
            current_year = datetime.now().year
            age = current_year - year_built
            
            if age > 50:
                violations.append("Property may not meet current building codes")
                recommendations.append("Consider building code compliance inspection")
            elif age > 20:
                recommendations.append("Property may need building code updates")
        
        # Environmental compliance
        if "environmental" in compliance_requirements:
            year_built = property_data.get("year_built", 0)
            if year_built < 1978:
                violations.append("Property built before 1978 - lead paint disclosure required")
                recommendations.append("Conduct lead paint inspection")
            
            recommendations.append("Verify no environmental hazards (asbestos, mold, etc.)")
        
        # Accessibility compliance
        if "accessibility" in compliance_requirements:
            square_feet = property_data.get("square_feet", 0)
            if square_feet > 3000:  # Commercial or large residential
                recommendations.append("Verify ADA compliance for accessibility")
            else:
                recommendations.append("Check accessibility requirements for residential property")
        
        # Determine overall compliance status
        compliance_status = "passed" if len(violations) == 0 else "failed"
        
        result = {
            "success": True,
            "property_id": property_id,
            "compliance_status": compliance_status,
            "violations": violations,
            "recommendations": recommendations,
            "jurisdiction": jurisdiction,
            "checked_at": datetime.now().isoformat()
        }
        
        # Store compliance check in database
        compliance_record = {
            "property_id": property_id,
            "compliance_data": result,
            "requirements_checked": compliance_requirements
        }
        db.insert_record("compliance/checks", compliance_record)
        
        logger.info(f"Compliance check for {property_id}: {compliance_status}")
        return result
        
    except Exception as e:
        logger.error(f"Error checking property compliance: {e}")
        return {"success": False, "error": str(e)}

@tool
def generate_legal_documents(
    document_type: str,
    property_data: Dict[str, Any],
    parties: List[Dict[str, str]],
    terms: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Generate legal documents for real estate transactions.
    
    Args:
        document_type: Type of document to generate
        property_data: Property information
        parties: List of parties involved
        terms: Transaction terms
    
    Returns:
        Dict containing document generation results
    """
    try:
        property_id = property_data.get("id", "unknown")
        document_id = f"doc_{document_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Generate document content based on type
        if document_type == "purchase_agreement":
            document_content = f"""
PURCHASE AGREEMENT

Property: {property_data.get('address', 'N/A')}
Property ID: {property_id}

Parties:
{chr(10).join([f"- {party.get('name', 'N/A')} ({party.get('role', 'N/A')})" for party in parties])}

Terms:
- Purchase Price: ${terms.get('purchase_price', 0):,}
- Closing Date: {terms.get('closing_date', 'TBD')}
- Contingencies: Standard real estate contingencies apply

This agreement is subject to standard real estate law and regulations.
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """.strip()
        
        elif document_type == "lease_agreement":
            document_content = f"""
LEASE AGREEMENT

Property: {property_data.get('address', 'N/A')}
Property ID: {property_id}

Parties:
{chr(10).join([f"- {party.get('name', 'N/A')} ({party.get('role', 'N/A')})" for party in parties])}

Terms:
- Monthly Rent: ${terms.get('monthly_rent', 0):,}
- Lease Term: {terms.get('lease_term', '12 months')}
- Security Deposit: ${terms.get('security_deposit', 0):,}

This lease is subject to local landlord-tenant laws.
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """.strip()
        
        else:
            document_content = f"""
LEGAL DOCUMENT

Type: {document_type}
Property: {property_data.get('address', 'N/A')}
Property ID: {property_id}

Parties:
{chr(10).join([f"- {party.get('name', 'N/A')} ({party.get('role', 'N/A')})" for party in parties])}

Terms: {json.dumps(terms, indent=2)}

Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """.strip()
        
        result = {
            "success": True,
            "document_type": document_type,
            "document_id": document_id,
            "document_content": document_content,
            "property_id": property_id,
            "generated_at": datetime.now().isoformat()
        }
        
        # Store document in database
        document_record = {
            "document_id": document_id,
            "document_type": document_type,
            "property_id": property_id,
            "parties": parties,
            "terms": terms,
            "content": document_content
        }
        db.insert_record("transactions/documents", document_record)
        
        logger.info(f"Generated {document_type} document: {document_id}")
        return result
        
    except Exception as e:
        logger.error(f"Error generating legal document: {e}")
        return {"success": False, "error": str(e)}

@tool
def track_compliance_deadlines(
    property_id: str,
    compliance_items: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Track compliance deadlines and requirements.
    
    Args:
        property_id: ID of the property
        compliance_items: List of compliance items with deadlines
    
    Returns:
        Dict containing deadline tracking results
    """
    try:
        current_date = datetime.now()
        total_items = len(compliance_items)
        completed_items = 0
        pending_items = 0
        overdue_items = 0
        
        for item in compliance_items:
            deadline_str = item.get("deadline", "")
            if deadline_str:
                try:
                    deadline = datetime.fromisoformat(deadline_str.replace('Z', '+00:00'))
                    if deadline < current_date:
                        overdue_items += 1
                    else:
                        pending_items += 1
                except ValueError:
                    pending_items += 1
            else:
                pending_items += 1
        
        # Calculate completion percentage
        completion_percentage = (completed_items / total_items * 100) if total_items > 0 else 0
        
        result = {
            "success": True,
            "property_id": property_id,
            "total_items": total_items,
            "completed_items": completed_items,
            "pending_items": pending_items,
            "overdue_items": overdue_items,
            "completion_percentage": round(completion_percentage, 2),
            "compliance_items": compliance_items,
            "deadlines": {
                "next_deadline": min([item.get("deadline", "") for item in compliance_items if item.get("deadline")], default="None"),
                "overdue_count": overdue_items,
                "urgent_items": [item for item in compliance_items if item.get("priority") == "high"]
            },
            "tracked_at": datetime.now().isoformat()
        }
        
        logger.info(f"Tracked compliance deadlines for {property_id}: {completion_percentage:.1f}% complete")
        return result
        
    except Exception as e:
        logger.error(f"Error tracking compliance deadlines: {e}")
        return {"success": False, "error": str(e)}