# Custom tools for property data listings agents

from agno.tools import tool
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlesearch import GoogleSearchTools
from typing import Dict, List, Any, Optional
import json
from datetime import datetime
import logging
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from database.db_utils import db

logger = logging.getLogger(__name__)

@tool
def import_property_data(
    source_type: str,
    data: List[Dict[str, Any]],
    source_name: str = "unknown",
    metadata: Dict[str, Any] = None
) -> Dict[str, Any]:
    """
    Import property data from various sources.
    
    Args:
        source_type: Type of data source (csv, mls, api, manual)
        data: List of property records
        source_name: Name of the data source
        metadata: Additional metadata about the import
    
    Returns:
        Dict containing import results
    """
    try:
        import_id = f"import_{source_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        processed_count = 0
        error_count = 0
        properties = []
        
        for record in data:
            try:
                # Standardize the property record
                standardized_record = {
                    "id": record.get("id", f"prop_{hash(record.get('address', ''))}"),
                    "address": record.get("address", ""),
                    "price": float(record.get("price", 0)),
                    "property_type": record.get("property_type", "unknown"),
                    "bedrooms": int(record.get("bedrooms", 0)),
                    "bathrooms": float(record.get("bathrooms", 0)),
                    "square_feet": int(record.get("square_feet", 0)),
                    "year_built": int(record.get("year_built", 0)),
                    "status": record.get("status", "active"),
                    "source": source_name,
                    "import_id": import_id,
                    "imported_at": datetime.now().isoformat()
                }
                
                # Insert into database
                prop_id = db.insert_record("properties/listings", standardized_record)
                properties.append(standardized_record)
                processed_count += 1
                
            except Exception as e:
                logger.error(f"Error processing property record: {e}")
                error_count += 1
        
        result = {
            "import_id": import_id,
            "source_type": source_type,
            "source_name": source_name,
            "total_records": len(data),
            "processed_count": processed_count,
            "error_count": error_count,
            "properties": properties,
            "imported_at": datetime.now().isoformat()
        }
        
        logger.info(f"Imported {processed_count} properties from {source_name}")
        return result
        
    except Exception as e:
        logger.error(f"Error importing property data: {e}")
        return {"error": str(e)}

@tool
def validate_property_data(property_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate property data for completeness and accuracy.
    
    Args:
        property_data: Property data to validate
    
    Returns:
        Dict containing validation results
    """
    try:
        property_id = property_data.get("id", "unknown")
        issues = []
        warnings = []
        
        # Required fields validation
        required_fields = ["address", "price", "property_type"]
        for field in required_fields:
            if not property_data.get(field):
                issues.append(f"Missing required field: {field}")
        
        # Price validation
        price = property_data.get("price", 0)
        if price <= 0:
            issues.append("Invalid price: must be greater than 0")
        elif price > 10000000:  # $10M
            warnings.append("Unusually high price")
        
        # Bedrooms validation
        bedrooms = property_data.get("bedrooms", 0)
        if bedrooms < 0:
            issues.append("Invalid bedrooms: cannot be negative")
        elif bedrooms > 20:
            warnings.append("Unusually high bedroom count")
        
        # Bathrooms validation
        bathrooms = property_data.get("bathrooms", 0)
        if bathrooms < 0:
            issues.append("Invalid bathrooms: cannot be negative")
        elif bathrooms > 10:
            warnings.append("Unusually high bathroom count")
        
        # Square footage validation
        square_feet = property_data.get("square_feet", 0)
        if square_feet < 0:
            issues.append("Invalid square footage: cannot be negative")
        elif square_feet > 50000:
            warnings.append("Unusually large square footage")
        
        # Year built validation
        year_built = property_data.get("year_built", 0)
        current_year = datetime.now().year
        if year_built > current_year:
            issues.append("Invalid year built: cannot be in the future")
        elif year_built < 1800:
            warnings.append("Very old property")
        
        is_valid = len(issues) == 0
        
        result = {
            "property_id": property_id,
            "is_valid": is_valid,
            "issues": issues,
            "warnings": warnings,
            "validated_at": datetime.now().isoformat()
        }
        
        logger.info(f"Validated property {property_id}: {'valid' if is_valid else 'invalid'}")
        return result
        
    except Exception as e:
        logger.error(f"Error validating property data: {e}")
        return {"error": str(e)}

@tool
def enrich_property_data(
    property_id: str,
    enrichment_sources: List[str] = None,
    include_geocoding: bool = True,
    include_amenities: bool = True,
    include_schools: bool = True
) -> Dict[str, Any]:
    """
    Enrich property data with external information.
    
    Args:
        property_id: ID of the property to enrich
        enrichment_sources: List of sources to use for enrichment
        include_geocoding: Whether to include geocoding data
        include_amenities: Whether to include amenities data
        include_schools: Whether to include school data
    
    Returns:
        Dict containing enrichment results
    """
    try:
        # Get property data
        property_data = db.get_record("properties/listings", property_id)
        if not property_data:
            return {"error": "Property not found"}
        
        enrichments = {}
        
        # Geocoding enrichment
        if include_geocoding:
            address = property_data.get("address", "")
            # Simulate geocoding (in real implementation, use Google Maps API)
            enrichments["geocoding"] = {
                "latitude": 37.7749 + (hash(address) % 1000) / 100000,
                "longitude": -122.4194 + (hash(address) % 1000) / 100000,
                "accuracy": "high",
                "source": "google_maps"
            }
        
        # Amenities enrichment
        if include_amenities:
            enrichments["amenities"] = {
                "nearby_restaurants": 15,
                "nearby_shopping": 8,
                "walk_score": 75,
                "transit_score": 60,
                "bike_score": 45
            }
        
        # Schools enrichment
        if include_schools:
            enrichments["schools"] = {
                "elementary_schools": [
                    {"name": "Local Elementary", "rating": 8, "distance": 0.5}
                ],
                "middle_schools": [
                    {"name": "Local Middle School", "rating": 7, "distance": 1.2}
                ],
                "high_schools": [
                    {"name": "Local High School", "rating": 9, "distance": 2.1}
                ]
            }
        
        # Update property with enrichments
        db.update_record("properties/listings", property_id, {
            "enrichments": enrichments,
            "enriched_at": datetime.now().isoformat()
        })
        
        result = {
            "property_id": property_id,
            "enriched_at": datetime.now().isoformat(),
            "sources_used": enrichment_sources or ["google_maps", "open_street_map"],
            "enrichments": enrichments
        }
        
        logger.info(f"Enriched property data for: {property_id}")
        return result
        
    except Exception as e:
        logger.error(f"Error enriching property data: {e}")
        return {"error": str(e)}

@tool
def detect_duplicate_properties(
    property_data: Dict[str, Any],
    similarity_threshold: float = 0.8
) -> Dict[str, Any]:
    """
    Detect duplicate properties based on similarity.
    
    Args:
        property_data: Property data to check for duplicates
        similarity_threshold: Threshold for considering properties as duplicates
    
    Returns:
        Dict containing duplicate detection results
    """
    try:
        property_id = property_data.get("id", "unknown")
        address = property_data.get("address", "").lower()
        price = property_data.get("price", 0)
        
        # Get all properties
        all_properties = db.read_table("properties/listings")
        similar_properties = []
        confidence_scores = []
        
        for prop in all_properties:
            if prop.get("id") == property_id:
                continue
            
            # Calculate similarity based on address and price
            prop_address = prop.get("address", "").lower()
            prop_price = prop.get("price", 0)
            
            # Address similarity (simple word matching)
            address_words = set(address.split())
            prop_address_words = set(prop_address.split())
            address_similarity = len(address_words.intersection(prop_address_words)) / max(len(address_words), 1)
            
            # Price similarity
            price_diff = abs(price - prop_price) / max(price, prop_price, 1)
            price_similarity = 1 - min(price_diff, 1)
            
            # Overall similarity
            overall_similarity = (address_similarity * 0.7 + price_similarity * 0.3)
            
            if overall_similarity >= similarity_threshold:
                similar_properties.append({
                    "id": prop.get("id"),
                    "address": prop.get("address"),
                    "price": prop.get("price"),
                    "similarity_score": overall_similarity
                })
                confidence_scores.append(overall_similarity)
        
        is_duplicate = len(similar_properties) > 0
        
        result = {
            "property_id": property_id,
            "is_duplicate": is_duplicate,
            "similar_properties": similar_properties,
            "confidence_scores": confidence_scores,
            "checked_at": datetime.now().isoformat()
        }
        
        logger.info(f"Duplicate check for {property_id}: {'duplicate found' if is_duplicate else 'no duplicates'}")
        return result
        
    except Exception as e:
        logger.error(f"Error detecting duplicate properties: {e}")
        return {"error": str(e)}

@tool
def standardize_property_format(
    property_data: Dict[str, Any],
    target_format: str = "standard"
) -> Dict[str, Any]:
    """
    Standardize property data format.
    
    Args:
        property_data: Raw property data
        target_format: Target format (standard, mls, api)
    
    Returns:
        Dict containing standardized property data
    """
    try:
        # Standardize address
        address = property_data.get("address", "").strip()
        if address:
            # Basic address standardization
            address = " ".join(word.capitalize() for word in address.split())
        
        # Standardize price
        price = property_data.get("price", 0)
        if isinstance(price, str):
            # Remove currency symbols and commas
            price = float(price.replace("$", "").replace(",", ""))
        
        # Standardize property type
        property_type = property_data.get("property_type", "").lower()
        type_mapping = {
            "house": "Single Family",
            "condo": "Condo",
            "apartment": "Apartment",
            "townhouse": "Townhouse"
        }
        property_type = type_mapping.get(property_type, property_type.title())
        
        # Standardize status
        status = property_data.get("status", "active").title()
        
        standardized = {
            "id": property_data.get("id", f"prop_{hash(address)}"),
            "address": address,
            "price": float(price),
            "property_type": property_type,
            "bedrooms": int(property_data.get("bedrooms", 0)),
            "bathrooms": float(property_data.get("bathrooms", 0)),
            "square_feet": int(property_data.get("square_feet", 0)),
            "year_built": int(property_data.get("year_built", 0)),
            "status": status,
            "standardized_at": datetime.now().isoformat()
        }
        
        logger.info(f"Standardized property format for: {standardized['id']}")
        return standardized
        
    except Exception as e:
        logger.error(f"Error standardizing property format: {e}")
        return {"error": str(e)}