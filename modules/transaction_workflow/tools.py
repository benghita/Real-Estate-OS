# Custom tools for transaction workflow agents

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
def create_transaction(
    property_data: Dict[str, Any],
    buyer_data: Dict[str, Any],
    seller_data: Dict[str, Any],
    transaction_type: str = "sale",
    terms: Dict[str, Any] = None
) -> Dict[str, Any]:
    """
    Create a new real estate transaction.
    
    Args:
        property_data: Property information
        buyer_data: Buyer information
        seller_data: Seller information
        transaction_type: Type of transaction (sale, rent, lease)
        terms: Transaction terms
    
    Returns:
        Dict containing transaction creation results
    """
    try:
        if terms is None:
            terms = {}
        
        property_id = property_data.get("id", "unknown")
        buyer_id = buyer_data.get("id", "unknown")
        seller_id = seller_data.get("id", "unknown")
        
        # Generate transaction ID
        transaction_id = f"txn_{property_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Define workflow steps based on transaction type
        if transaction_type == "sale":
            workflow_steps = [
                {"step": "initiated", "description": "Transaction initiated", "status": "completed"},
                {"step": "offer_submitted", "description": "Offer submitted and accepted", "status": "pending"},
                {"step": "inspection", "description": "Property inspection", "status": "pending"},
                {"step": "financing", "description": "Loan approval and financing", "status": "pending"},
                {"step": "appraisal", "description": "Property appraisal", "status": "pending"},
                {"step": "title_search", "description": "Title search and insurance", "status": "pending"},
                {"step": "closing", "description": "Closing and transfer", "status": "pending"}
            ]
        else:  # rent/lease
            workflow_steps = [
                {"step": "initiated", "description": "Transaction initiated", "status": "completed"},
                {"step": "application", "description": "Rental application", "status": "pending"},
                {"step": "credit_check", "description": "Credit and background check", "status": "pending"},
                {"step": "lease_signing", "description": "Lease agreement signing", "status": "pending"},
                {"step": "move_in", "description": "Move-in and key transfer", "status": "pending"}
            ]
        
        # Create timeline
        timeline = [
            {
                "date": datetime.now().isoformat(),
                "event": "Transaction created",
                "description": f"{transaction_type.title()} transaction initiated",
                "status": "completed"
            }
        ]
        
        transaction_record = {
            "transaction_id": transaction_id,
            "property_id": property_id,
            "buyer_id": buyer_id,
            "seller_id": seller_id,
            "transaction_type": transaction_type,
            "terms": terms,
            "workflow_steps": workflow_steps,
            "timeline": timeline,
            "status": "initiated",
            "created_at": datetime.now().isoformat()
        }
        
        # Store transaction in database
        db.insert_record("transactions/transactions", transaction_record)
        
        result = {
            "success": True,
            "transaction_id": transaction_id,
            "workflow_steps": workflow_steps,
            "timeline": timeline,
            "transaction_type": transaction_type,
            "status": "initiated",
            "property_id": property_id,
            "buyer_id": buyer_id,
            "seller_id": seller_id,
            "created_at": datetime.now().isoformat()
        }
        
        logger.info(f"Created transaction: {transaction_id}")
        return result
        
    except Exception as e:
        logger.error(f"Error creating transaction: {e}")
        return {"success": False, "error": str(e)}

@tool
def update_transaction_status(
    transaction_id: str,
    new_status: str,
    notes: str = "",
    updated_by: str = "system"
) -> Dict[str, Any]:
    """
    Update the status of a transaction.
    
    Args:
        transaction_id: ID of the transaction
        new_status: New status for the transaction
        notes: Notes about the status change
        updated_by: Who updated the status
    
    Returns:
        Dict containing update results
    """
    try:
        # Get existing transaction
        transaction = db.get_record("transactions/transactions", transaction_id)
        if not transaction:
            return {"success": False, "error": "Transaction not found"}
        
        # Update status
        updates = {
            "status": new_status,
            "last_updated": datetime.now().isoformat(),
            "updated_by": updated_by
        }
        
        # Add to timeline
        timeline_entry = {
            "date": datetime.now().isoformat(),
            "event": f"Status changed to {new_status}",
            "description": notes or f"Transaction status updated to {new_status}",
            "updated_by": updated_by,
            "status": "completed"
        }
        
        if "timeline" not in transaction:
            transaction["timeline"] = []
        transaction["timeline"].append(timeline_entry)
        updates["timeline"] = transaction["timeline"]
        
        # Update workflow steps
        if "workflow_steps" in transaction:
            for step in transaction["workflow_steps"]:
                if step["step"] == new_status:
                    step["status"] = "completed"
                    break
            updates["workflow_steps"] = transaction["workflow_steps"]
        
        # Determine next steps
        next_steps = []
        if new_status == "in_progress":
            next_steps = ["Schedule inspection", "Begin financing process"]
        elif new_status == "pending_approval":
            next_steps = ["Review documents", "Coordinate with lenders"]
        elif new_status == "approved":
            next_steps = ["Schedule closing", "Prepare final documents"]
        elif new_status == "completed":
            next_steps = ["Transaction closed", "Transfer ownership"]
        
        # Update transaction in database
        success = db.update_record("transactions/transactions", transaction_id, updates)
        
        if success:
            result = {
                "success": True,
                "transaction_id": transaction_id,
                "new_status": new_status,
                "next_steps": next_steps,
                "updated_at": datetime.now().isoformat()
            }
            
            logger.info(f"Updated transaction {transaction_id} to status: {new_status}")
            return result
        else:
            return {"success": False, "error": "Failed to update transaction"}
        
    except Exception as e:
        logger.error(f"Error updating transaction status: {e}")
        return {"success": False, "error": str(e)}

@tool
def manage_transaction_documents(
    transaction_id: str,
    document_type: str,
    action: str,
    document_data: Dict[str, Any] = None
) -> Dict[str, Any]:
    """
    Manage documents for a transaction.
    
    Args:
        transaction_id: ID of the transaction
        document_type: Type of document
        action: Action to perform (add, update, remove)
        document_data: Document data
    
    Returns:
        Dict containing document management results
    """
    try:
        if document_data is None:
            document_data = {}
        
        # Generate document ID
        document_id = f"doc_{document_type}_{transaction_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        if action == "add":
            document_record = {
                "document_id": document_id,
                "transaction_id": transaction_id,
                "document_type": document_type,
                "data": document_data,
                "status": "draft",
                "created_at": datetime.now().isoformat()
            }
            
            # Store document in database
            db.insert_record("transactions/documents", document_record)
            
            # Get required documents for transaction type
            required_documents = [
                "purchase_agreement",
                "property_disclosure",
                "inspection_report",
                "title_insurance",
                "closing_statement"
            ]
            
            # Get completed documents
            all_docs = db.read_table("transactions/documents")
            completed_docs = [doc for doc in all_docs if doc.get("transaction_id") == transaction_id and doc.get("status") == "completed"]
            pending_docs = [doc for doc in all_docs if doc.get("transaction_id") == transaction_id and doc.get("status") == "draft"]
            
            result = {
                "success": True,
                "document_id": document_id,
                "required_documents": required_documents,
                "completed_documents": [doc["document_type"] for doc in completed_docs],
                "pending_documents": [doc["document_type"] for doc in pending_docs],
                "document_type": document_type,
                "action": action,
                "created_at": datetime.now().isoformat()
            }
            
            logger.info(f"Added document {document_type} to transaction {transaction_id}")
            return result
        
        else:
            return {"success": False, "error": f"Action '{action}' not supported"}
        
    except Exception as e:
        logger.error(f"Error managing transaction documents: {e}")
        return {"success": False, "error": str(e)}

@tool
def track_transaction_progress(
    transaction_id: str,
    include_milestones: bool = True,
    include_documents: bool = True,
    include_timeline: bool = True
) -> Dict[str, Any]:
    """
    Track the progress of a transaction.
    
    Args:
        transaction_id: ID of the transaction
        include_milestones: Whether to include milestone information
        include_documents: Whether to include document information
        include_timeline: Whether to include timeline information
    
    Returns:
        Dict containing progress tracking results
    """
    try:
        # Get transaction data
        transaction = db.get_record("transactions/transactions", transaction_id)
        if not transaction:
            return {"success": False, "error": "Transaction not found"}
        
        # Calculate progress percentage
        workflow_steps = transaction.get("workflow_steps", [])
        completed_steps = len([step for step in workflow_steps if step.get("status") == "completed"])
        total_steps = len(workflow_steps)
        progress_percentage = (completed_steps / total_steps * 100) if total_steps > 0 else 0
        
        # Get milestones
        milestones = []
        if include_milestones:
            milestones = [
                {
                    "milestone": step["step"],
                    "description": step["description"],
                    "status": step["status"],
                    "completed": step["status"] == "completed"
                }
                for step in workflow_steps
            ]
        
        # Get documents
        documents = []
        if include_documents:
            all_docs = db.read_table("transactions/documents")
            transaction_docs = [doc for doc in all_docs if doc.get("transaction_id") == transaction_id]
            documents = [
                {
                    "document_id": doc["document_id"],
                    "document_type": doc["document_type"],
                    "status": doc["status"],
                    "created_at": doc["created_at"]
                }
                for doc in transaction_docs
            ]
        
        # Get timeline
        timeline = []
        if include_timeline:
            timeline = transaction.get("timeline", [])
        
        # Identify next actions
        next_actions = []
        for step in workflow_steps:
            if step.get("status") == "pending":
                next_actions.append(step["description"])
                break
        
        # Identify risks
        risks = []
        if progress_percentage < 25:
            risks.append("Transaction in early stages - monitor closely")
        if progress_percentage > 75 and transaction.get("status") != "completed":
            risks.append("Transaction near completion - ensure all requirements met")
        
        result = {
            "success": True,
            "current_status": transaction.get("status", "unknown"),
            "progress_percentage": round(progress_percentage, 2),
            "milestones": milestones,
            "documents": documents,
            "timeline": timeline,
            "next_actions": next_actions,
            "risks": risks,
            "transaction_id": transaction_id,
            "tracked_at": datetime.now().isoformat()
        }
        
        logger.info(f"Tracked progress for transaction {transaction_id}: {progress_percentage:.1f}% complete")
        return result
        
    except Exception as e:
        logger.error(f"Error tracking transaction progress: {e}")
        return {"success": False, "error": str(e)}

@tool
def handle_transaction_issues(
    transaction_id: str,
    issue_type: str,
    issue_description: str,
    priority: str = "medium",
    assigned_to: str = "system"
) -> Dict[str, Any]:
    """
    Handle issues that arise during a transaction.
    
    Args:
        transaction_id: ID of the transaction
        issue_type: Type of issue
        issue_description: Description of the issue
        priority: Priority level (low, medium, high, critical)
        assigned_to: Who the issue is assigned to
    
    Returns:
        Dict containing issue handling results
    """
    try:
        # Generate issue ID
        issue_id = f"issue_{transaction_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Define resolution steps based on issue type
        resolution_steps = []
        if issue_type == "financing":
            resolution_steps = [
                "Contact lender for status update",
                "Review loan application requirements",
                "Provide additional documentation if needed",
                "Schedule follow-up with loan officer"
            ]
        elif issue_type == "inspection":
            resolution_steps = [
                "Schedule property inspection",
                "Review inspection report",
                "Negotiate repairs if needed",
                "Update transaction status"
            ]
        elif issue_type == "title":
            resolution_steps = [
                "Order title search",
                "Review title report",
                "Resolve any title issues",
                "Obtain title insurance"
            ]
        else:  # documentation
            resolution_steps = [
                "Identify missing documents",
                "Request documents from parties",
                "Review document completeness",
                "Update transaction records"
            ]
        
        # Create issue record
        issue_record = {
            "issue_id": issue_id,
            "transaction_id": transaction_id,
            "issue_type": issue_type,
            "description": issue_description,
            "priority": priority,
            "assigned_to": assigned_to,
            "status": "open",
            "resolution_steps": resolution_steps,
            "created_at": datetime.now().isoformat()
        }
        
        # Store issue in database
        db.insert_record("transactions/issues", issue_record)
        
        result = {
            "success": True,
            "issue_id": issue_id,
            "issue_type": issue_type,
            "priority": priority,
            "resolution_steps": resolution_steps,
            "assigned_to": assigned_to,
            "transaction_id": transaction_id,
            "created_at": datetime.now().isoformat()
        }
        
        logger.info(f"Handled issue {issue_id} for transaction {transaction_id}")
        return result
        
    except Exception as e:
        logger.error(f"Error handling transaction issue: {e}")
        return {"success": False, "error": str(e)}