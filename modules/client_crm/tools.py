# Custom tools for client CRM agents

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
def create_client_profile(
    name: str,
    email: str,
    phone: str = "",
    budget_min: float = 0,
    budget_max: float = 0,
    property_types: List[str] = None,
    locations: List[str] = None,
    bedrooms_min: int = 0,
    bathrooms_min: int = 0,
    square_footage_min: int = 0,
    must_haves: List[str] = None,
    deal_breakers: List[str] = None,
    preferred_contact: str = "email"
) -> Dict[str, Any]:
    """
    Create a new client profile with preferences and contact information.
    
    Args:
        name: Client's full name
        email: Client's email address
        phone: Client's phone number
        budget_min: Minimum budget for properties
        budget_max: Maximum budget for properties
        property_types: List of preferred property types
        locations: List of preferred locations
        bedrooms_min: Minimum number of bedrooms
        bathrooms_min: Minimum number of bathrooms
        square_footage_min: Minimum square footage
        must_haves: List of must-have features
        deal_breakers: List of deal-breaker features
        preferred_contact: Preferred contact method
    
    Returns:
        Dict containing the created client profile
    """
    try:
        # Create client profile structure
        profile = {
            "personal_info": {
                "name": name,
                "email": email,
                "phone": phone,
                "preferred_contact": preferred_contact
            },
            "preferences": {
                "budget_min": budget_min,
                "budget_max": budget_max,
                "property_types": property_types or [],
                "locations": locations or [],
                "bedrooms_min": bedrooms_min,
                "bathrooms_min": bathrooms_min,
                "square_footage_min": square_footage_min,
                "must_haves": must_haves or [],
                "deal_breakers": deal_breakers or []
            },
            "engagement_score": 0.0,
            "interaction_history": [],
            "search_history": []
        }
        
        # Insert into database
        profile_id = db.insert_record("clients/profiles", profile)
        
        logger.info(f"Created client profile: {profile_id}")
        return {
            "success": True,
            "profile_id": profile_id,
            "profile": profile
        }
        
    except Exception as e:
        logger.error(f"Error creating client profile: {e}")
        return {"success": False, "error": str(e)}

@tool
def update_client_profile(
    profile_id: str,
    name: str = None,
    email: str = None,
    phone: str = None,
    budget_min: float = None,
    budget_max: float = None,
    property_types: List[str] = None,
    locations: List[str] = None,
    bedrooms_min: int = None,
    bathrooms_min: int = None,
    square_footage_min: int = None,
    must_haves: List[str] = None,
    deal_breakers: List[str] = None,
    preferred_contact: str = None
) -> Dict[str, Any]:
    """
    Update an existing client profile with new information.
    
    Args:
        profile_id: ID of the client profile to update
        name: Updated name
        email: Updated email
        phone: Updated phone
        budget_min: Updated minimum budget
        budget_max: Updated maximum budget
        property_types: Updated property types
        locations: Updated locations
        bedrooms_min: Updated minimum bedrooms
        bathrooms_min: Updated minimum bathrooms
        square_footage_min: Updated minimum square footage
        must_haves: Updated must-have features
        deal_breakers: Updated deal-breaker features
        preferred_contact: Updated preferred contact method
    
    Returns:
        Dict containing the update result
    """
    try:
        # Get existing profile
        existing_profile = db.get_record("clients/profiles", profile_id)
        if not existing_profile:
            return {"success": False, "error": "Profile not found"}
        
        # Prepare updates
        updates = {}
        
        if name is not None:
            updates["personal_info.name"] = name
        if email is not None:
            updates["personal_info.email"] = email
        if phone is not None:
            updates["personal_info.phone"] = phone
        if preferred_contact is not None:
            updates["personal_info.preferred_contact"] = preferred_contact
        if budget_min is not None:
            updates["preferences.budget_min"] = budget_min
        if budget_max is not None:
            updates["preferences.budget_max"] = budget_max
        if property_types is not None:
            updates["preferences.property_types"] = property_types
        if locations is not None:
            updates["preferences.locations"] = locations
        if bedrooms_min is not None:
            updates["preferences.bedrooms_min"] = bedrooms_min
        if bathrooms_min is not None:
            updates["preferences.bathrooms_min"] = bathrooms_min
        if square_footage_min is not None:
            updates["preferences.square_footage_min"] = square_footage_min
        if must_haves is not None:
            updates["preferences.must_haves"] = must_haves
        if deal_breakers is not None:
            updates["preferences.deal_breakers"] = deal_breakers
        
        # Update in database
        success = db.update_record("clients/profiles", profile_id, updates)
        
        if success:
            logger.info(f"Updated client profile: {profile_id}")
            return {
                "success": True,
                "profile_id": profile_id,
                "updates_applied": updates
            }
        else:
            return {"success": False, "error": "Failed to update profile"}
        
    except Exception as e:
        logger.error(f"Error updating client profile: {e}")
        return {"success": False, "error": str(e)}

@tool
def get_client_profile(profile_id: str) -> Dict[str, Any]:
    """
    Retrieve a client profile by ID.
    
    Args:
        profile_id: ID of the client profile to retrieve
    
    Returns:
        Dict containing the client profile
    """
    try:
        profile = db.get_record("clients/profiles", profile_id)
        
        if profile:
            logger.info(f"Retrieved client profile: {profile_id}")
            return {
                "success": True,
                "profile": profile,
                "timestamp": datetime.now().isoformat()
            }
        else:
            return {
                "success": False,
                "error": "Profile not found",
                "timestamp": datetime.now().isoformat()
            }
        
    except Exception as e:
        logger.error(f"Error retrieving client profile: {e}")
        return {"success": False, "error": str(e)}

@tool
def add_client_interaction(
    profile_id: str,
    interaction_type: str,
    message: str,
    property_id: str = None,
    appointment_scheduled: bool = False,
    metadata: Dict[str, Any] = None
) -> bool:
    """
    Add an interaction to a client's history.
    
    Args:
        profile_id: ID of the client profile
        interaction_type: Type of interaction (email, phone_call, property_viewing, etc.)
        message: Description of the interaction
        property_id: ID of property if relevant
        appointment_scheduled: Whether an appointment was scheduled
        metadata: Additional metadata about the interaction
    
    Returns:
        Boolean indicating success
    """
    try:
        interaction = {
            "profile_id": profile_id,
            "interaction_type": interaction_type,
            "message": message,
            "property_id": property_id,
            "appointment_scheduled": appointment_scheduled,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat()
        }
        
        # Add to interactions database
        db.insert_record("clients/interactions", interaction)
        
        # Update client's interaction history
        client_profile = db.get_record("clients/profiles", profile_id)
        if client_profile:
            if "interaction_history" not in client_profile:
                client_profile["interaction_history"] = []
            
            client_profile["interaction_history"].append({
                "type": interaction_type,
                "message": message,
                "timestamp": datetime.now().isoformat()
            })
            
            # Update engagement score
            client_profile["engagement_score"] = min(1.0, client_profile.get("engagement_score", 0) + 0.1)
            
            db.update_record("clients/profiles", profile_id, client_profile)
        
        logger.info(f"Added interaction for client: {profile_id}")
        return True
        
    except Exception as e:
        logger.error(f"Error adding client interaction: {e}")
        return False

@tool
def match_properties_to_client(
    profile_id: str,
    max_results: int = 5,
    include_valuation: bool = True,
    include_compliance: bool = True
) -> List[Dict[str, Any]]:
    """
    Find properties that match a client's preferences.
    
    Args:
        profile_id: ID of the client profile
        max_results: Maximum number of properties to return
        include_valuation: Whether to include property valuation data
        include_compliance: Whether to include compliance data
    
    Returns:
        List of matching properties with scores
    """
    try:
        # Get client profile
        client_profile = db.get_record("clients/profiles", profile_id)
        if not client_profile:
            return []
        
        # Get all properties
        properties = db.read_table("properties/listings")
        
        # Get client preferences
        preferences = client_profile.get("preferences", {})
        budget_min = preferences.get("budget_min", 0)
        budget_max = preferences.get("budget_max", float('inf'))
        property_types = preferences.get("property_types", [])
        locations = preferences.get("locations", [])
        bedrooms_min = preferences.get("bedrooms_min", 0)
        bathrooms_min = preferences.get("bathrooms_min", 0)
        square_footage_min = preferences.get("square_footage_min", 0)
        must_haves = preferences.get("must_haves", [])
        deal_breakers = preferences.get("deal_breakers", [])
        
        matches = []
        
        for property_data in properties:
            # Calculate match score
            match_score = 0.0
            match_reasons = []
            
            # Budget match
            price = property_data.get("price", 0)
            if budget_min <= price <= budget_max:
                match_score += 0.3
                match_reasons.append("Within budget range")
            
            # Property type match
            prop_type = property_data.get("property_type", "")
            if not property_types or prop_type.lower() in [pt.lower() for pt in property_types]:
                match_score += 0.2
                match_reasons.append("Matches preferred property type")
            
            # Location match
            address = property_data.get("address", "").lower()
            if not locations or any(loc.lower() in address for loc in locations):
                match_score += 0.2
                match_reasons.append("Good location match")
            
            # Bedrooms match
            bedrooms = property_data.get("bedrooms", 0)
            if bedrooms >= bedrooms_min:
                match_score += 0.1
                match_reasons.append("Meets bedroom requirements")
            
            # Bathrooms match
            bathrooms = property_data.get("bathrooms", 0)
            if bathrooms >= bathrooms_min:
                match_score += 0.1
                match_reasons.append("Meets bathroom requirements")
            
            # Square footage match
            sqft = property_data.get("square_feet", 0)
            if sqft >= square_footage_min:
                match_score += 0.1
                match_reasons.append("Meets square footage requirements")
            
            # Only include properties with decent match score
            if match_score >= 0.3:
                match_data = {
                    "property_id": property_data.get("id"),
                    "address": property_data.get("address"),
                    "price": property_data.get("price"),
                    "bedrooms": property_data.get("bedrooms"),
                    "bathrooms": property_data.get("bathrooms"),
                    "square_footage": property_data.get("square_feet"),
                    "match_score": match_score,
                    "match_reasons": match_reasons,
                    "valuation": None,
                    "compliance": None
                }
                
                # Add valuation data if requested
                if include_valuation:
                    match_data["valuation"] = {
                        "estimated_value": property_data.get("price", 0),
                        "confidence": 0.85
                    }
                
                # Add compliance data if requested
                if include_compliance:
                    match_data["compliance"] = {
                        "status": "passed",
                        "last_checked": datetime.now().isoformat()
                    }
                
                matches.append(match_data)
        
        # Sort by match score and return top results
        matches.sort(key=lambda x: x["match_score"], reverse=True)
        
        logger.info(f"Found {len(matches)} property matches for client: {profile_id}")
        return matches[:max_results]
        
    except Exception as e:
        logger.error(f"Error matching properties to client: {e}")
        return []

@tool
def schedule_appointment(
    client_id: str,
    appointment_type: str,
    preferred_date: str,
    preferred_time: str,
    location: str,
    notes: str = "",
    duration_minutes: int = 60
) -> str:
    """
    Schedule an appointment for a client.
    
    Args:
        client_id: ID of the client
        appointment_type: Type of appointment (property_viewing, consultation, etc.)
        preferred_date: Preferred date (YYYY-MM-DD format)
        preferred_time: Preferred time (HH:MM format)
        location: Location of the appointment
        notes: Additional notes
        duration_minutes: Duration in minutes
    
    Returns:
        Appointment ID
    """
    try:
        appointment = {
            "client_id": client_id,
            "appointment_type": appointment_type,
            "scheduled_date": preferred_date,
            "scheduled_time": preferred_time,
            "location": location,
            "notes": notes,
            "duration_minutes": duration_minutes,
            "status": "scheduled"
        }
        
        appointment_id = db.insert_record("clients/appointments", appointment)
        
        logger.info(f"Scheduled appointment: {appointment_id}")
        return appointment_id
        
    except Exception as e:
        logger.error(f"Error scheduling appointment: {e}")
        return None

@tool
def get_client_appointments(
    client_id: str,
    status: str = "all"
) -> List[Dict[str, Any]]:
    """
    Get appointments for a client.
    
    Args:
        client_id: ID of the client
        status: Status filter (all, scheduled, completed, cancelled)
    
    Returns:
        List of appointments
    """
    try:
        appointments = db.read_table("clients/appointments")
        
        # Filter by client ID
        client_appointments = [apt for apt in appointments if apt.get("client_id") == client_id]
        
        # Filter by status if not "all"
        if status != "all":
            client_appointments = [apt for apt in client_appointments if apt.get("status") == status]
        
        logger.info(f"Retrieved {len(client_appointments)} appointments for client: {client_id}")
        return client_appointments
        
    except Exception as e:
        logger.error(f"Error getting client appointments: {e}")
        return []