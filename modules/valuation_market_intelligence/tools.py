# Custom tools for valuation and market intelligence agents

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
def estimate_property_value(
    property_data: Dict[str, Any],
    valuation_method: str = "comparable_sales",
    include_rental_yield: bool = True
) -> Dict[str, Any]:
    """
    Estimate property value using various methods.
    
    Args:
        property_data: Property information
        valuation_method: Method to use (comparable_sales, income_approach, cost_approach)
        include_rental_yield: Whether to include rental yield calculation
    
    Returns:
        Dict containing valuation results
    """
    try:
        # Extract property details
        address = property_data.get("address", "")
        bedrooms = property_data.get("bedrooms", 0)
        bathrooms = property_data.get("bathrooms", 0)
        square_feet = property_data.get("square_feet", 0)
        year_built = property_data.get("year_built", 0)
        condition = property_data.get("condition", "good")
        
        # Base value calculation (simplified)
        base_price_per_sqft = 300  # Base price per square foot
        
        # Adjustments based on property characteristics
        if bedrooms >= 4:
            base_price_per_sqft += 50
        if bathrooms >= 3:
            base_price_per_sqft += 30
        
        # Age adjustment
        current_year = datetime.now().year
        age = current_year - year_built
        if age < 5:
            base_price_per_sqft += 100
        elif age > 30:
            base_price_per_sqft -= 50
        
        # Condition adjustment
        condition_multipliers = {
            "excellent": 1.2,
            "good": 1.0,
            "fair": 0.8,
            "poor": 0.6
        }
        condition_multiplier = condition_multipliers.get(condition, 1.0)
        
        # Calculate estimated value
        estimated_value = square_feet * base_price_per_sqft * condition_multiplier
        
        # Add some market variation
        market_variation = 0.1  # ±10%
        low_estimate = estimated_value * (1 - market_variation)
        high_estimate = estimated_value * (1 + market_variation)
        
        # Calculate price per square foot
        price_per_sqft = estimated_value / max(square_feet, 1)
        
        # Calculate confidence score
        confidence_score = 0.85  # Base confidence
        
        result = {
            "success": True,
            "estimated_value": {
                "low": int(low_estimate),
                "mid": int(estimated_value),
                "high": int(high_estimate)
            },
            "price_per_sqft": round(price_per_sqft, 2),
            "confidence_score": confidence_score,
            "valuation_method": valuation_method,
            "property_id": property_data.get("id", "unknown"),
            "calculated_at": datetime.now().isoformat()
        }
        
        # Add rental yield if requested
        if include_rental_yield:
            # Estimate monthly rent (simplified)
            monthly_rent = estimated_value * 0.004  # 0.4% of value per month
            annual_rent = monthly_rent * 12
            rental_yield = (annual_rent / estimated_value) * 100
            
            result["rental_analysis"] = {
                "estimated_monthly_rent": int(monthly_rent),
                "estimated_annual_rent": int(annual_rent),
                "rental_yield_percent": round(rental_yield, 2)
            }
        
        # Store valuation in database
        valuation_record = {
            "property_id": property_data.get("id", "unknown"),
            "valuation_data": result,
            "method": valuation_method
        }
        db.insert_record("properties/valuations", valuation_record)
        
        logger.info(f"Estimated value for property: ${estimated_value:,.0f}")
        return result
        
    except Exception as e:
        logger.error(f"Error estimating property value: {e}")
        return {"success": False, "error": str(e)}

@tool
def analyze_market_trends(
    location: str,
    property_type: str = "house",
    time_period_months: int = 12,
    include_forecast: bool = True
) -> Dict[str, Any]:
    """
    Analyze market trends for a specific location and property type.
    
    Args:
        location: Location to analyze
        property_type: Type of property
        time_period_months: Time period for analysis
        include_forecast: Whether to include market forecast
    
    Returns:
        Dict containing market analysis
    """
    try:
        # Simulate market data (in real implementation, use market data APIs)
        base_price = 500000
        price_change_percent = 5.2
        price_per_sqft = 225
        price_per_sqft_change = 3.1
        total_sales = 1250
        avg_days_on_market = 45
        inventory_level = 2.3
        sales_velocity = 0.8
        supply_demand_ratio = 0.85
        
        market_trends = {
            "location": location,
            "property_type": property_type,
            "time_period_months": time_period_months,
            "average_price": base_price,
            "price_change_percent": price_change_percent,
            "price_per_sqft": price_per_sqft,
            "price_per_sqft_change": price_per_sqft_change,
            "total_sales": total_sales,
            "average_days_on_market": avg_days_on_market,
            "inventory_level": inventory_level,
            "sales_velocity": sales_velocity,
            "supply_demand_ratio": supply_demand_ratio,
            "market_temperature": "Hot" if price_change_percent > 3 else "Moderate",
            "buyer_activity": "High" if sales_velocity > 0.7 else "Moderate",
            "seller_activity": "Moderate"
        }
        
        result = {
            "success": True,
            "market_trends": market_trends,
            "price_trend": "increasing" if price_change_percent > 0 else "decreasing",
            "analyzed_at": datetime.now().isoformat()
        }
        
        # Add forecast if requested
        if include_forecast:
            forecast = {
                "next_6_months": {
                    "predicted_price_change": 2.5,
                    "confidence": 0.75,
                    "key_factors": ["interest_rates", "inventory_levels", "economic_conditions"]
                },
                "next_12_months": {
                    "predicted_price_change": 4.8,
                    "confidence": 0.65,
                    "key_factors": ["demographic_shifts", "job_growth", "development_activity"]
                }
            }
            result["forecast"] = forecast
        
        logger.info(f"Analyzed market trends for {location}")
        return result
        
    except Exception as e:
        logger.error(f"Error analyzing market trends: {e}")
        return {"success": False, "error": str(e)}

@tool
def calculate_investment_score(
    property_data: Dict[str, Any],
    valuation_data: Dict[str, Any],
    market_trends: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Calculate investment score for a property.
    
    Args:
        property_data: Property information
        valuation_data: Property valuation data
        market_trends: Market trends data
    
    Returns:
        Dict containing investment analysis
    """
    try:
        # Extract key metrics
        property_price = property_data.get("price", 0)
        estimated_value = valuation_data.get("estimated_value", {}).get("mid", property_price)
        confidence = valuation_data.get("confidence_score", 0.5)
        price_trend = market_trends.get("price_trend", "stable")
        market_temperature = market_trends.get("market_temperature", "Moderate")
        
        # Calculate investment score components
        # Value appreciation potential (0-40 points)
        value_ratio = estimated_value / max(property_price, 1)
        if value_ratio > 1.1:
            appreciation_score = 40
        elif value_ratio > 1.0:
            appreciation_score = 30
        elif value_ratio > 0.9:
            appreciation_score = 20
        else:
            appreciation_score = 10
        
        # Market trend score (0-30 points)
        if price_trend == "increasing" and market_temperature == "Hot":
            trend_score = 30
        elif price_trend == "increasing":
            trend_score = 20
        elif price_trend == "stable":
            trend_score = 15
        else:
            trend_score = 5
        
        # Confidence score (0-20 points)
        confidence_score = int(confidence * 20)
        
        # Liquidity score (0-10 points)
        liquidity_score = 8 if market_temperature == "Hot" else 5
        
        # Total investment score
        total_score = appreciation_score + trend_score + confidence_score + liquidity_score
        
        # Investment grade
        if total_score >= 85:
            grade = "A"
        elif total_score >= 70:
            grade = "B"
        elif total_score >= 55:
            grade = "C"
        elif total_score >= 40:
            grade = "D"
        else:
            grade = "F"
        
        # ROI analysis
        roi_analysis = {
            "potential_appreciation": f"{((estimated_value - property_price) / property_price * 100):.1f}%",
            "risk_level": "Low" if total_score >= 70 else "Medium" if total_score >= 50 else "High",
            "investment_timeline": "Short-term" if market_temperature == "Hot" else "Long-term"
        }
        
        # Liquidity analysis
        liquidity_analysis = {
            "market_activity": "High" if market_temperature == "Hot" else "Moderate",
            "time_to_sell": "30-60 days" if market_temperature == "Hot" else "60-90 days",
            "competition_level": "High" if market_temperature == "Hot" else "Moderate"
        }
        
        # Stability analysis
        stability_analysis = {
            "market_stability": "High" if price_trend == "stable" else "Medium",
            "economic_factors": "Favorable" if market_temperature == "Hot" else "Neutral",
            "regulatory_risk": "Low"
        }
        
        result = {
            "success": True,
            "investment_score": total_score,
            "investment_grade": grade,
            "roi_analysis": roi_analysis,
            "liquidity_analysis": liquidity_analysis,
            "stability_analysis": stability_analysis,
            "calculated_at": datetime.now().isoformat()
        }
        
        logger.info(f"Calculated investment score: {total_score} (Grade: {grade})")
        return result
        
    except Exception as e:
        logger.error(f"Error calculating investment score: {e}")
        return {"success": False, "error": str(e)}

@tool
def find_comparable_properties(
    property_data: Dict[str, Any],
    radius_miles: float = 5.0,
    max_results: int = 5,
    time_period_months: int = 12
) -> Dict[str, Any]:
    """
    Find comparable properties for valuation.
    
    Args:
        property_data: Property to find comparables for
        radius_miles: Search radius in miles
        max_results: Maximum number of comparables
        time_period_months: Time period for comparable sales
    
    Returns:
        Dict containing comparable properties
    """
    try:
        # Get all properties from database
        all_properties = db.read_table("properties/listings")
        
        target_bedrooms = property_data.get("bedrooms", 0)
        target_bathrooms = property_data.get("bathrooms", 0)
        target_sqft = property_data.get("square_feet", 0)
        target_type = property_data.get("property_type", "")
        
        comparables = []
        
        for prop in all_properties:
            if prop.get("id") == property_data.get("id"):
                continue
            
            # Calculate similarity score
            bedrooms_diff = abs(prop.get("bedrooms", 0) - target_bedrooms)
            bathrooms_diff = abs(prop.get("bathrooms", 0) - target_bathrooms)
            sqft_diff = abs(prop.get("square_feet", 0) - target_sqft)
            
            # Similarity scoring (lower difference = higher score)
            bedroom_score = max(0, 1 - (bedrooms_diff / max(target_bedrooms, 1)))
            bathroom_score = max(0, 1 - (bathrooms_diff / max(target_bathrooms, 1)))
            sqft_score = max(0, 1 - (sqft_diff / max(target_sqft, 1)))
            
            # Type match
            type_score = 1.0 if prop.get("property_type", "").lower() == target_type.lower() else 0.5
            
            # Overall similarity
            similarity = (bedroom_score * 0.3 + bathroom_score * 0.2 + sqft_score * 0.3 + type_score * 0.2)
            
            if similarity >= 0.6:  # Minimum similarity threshold
                comparable = {
                    "id": prop.get("id"),
                    "address": prop.get("address"),
                    "price": prop.get("price"),
                    "bedrooms": prop.get("bedrooms"),
                    "bathrooms": prop.get("bathrooms"),
                    "square_feet": prop.get("square_feet"),
                    "property_type": prop.get("property_type"),
                    "similarity_score": round(similarity, 3),
                    "price_per_sqft": round(prop.get("price", 0) / max(prop.get("square_feet", 1), 1), 2)
                }
                comparables.append(comparable)
        
        # Sort by similarity and limit results
        comparables.sort(key=lambda x: x["similarity_score"], reverse=True)
        comparables = comparables[:max_results]
        
        # Calculate average price per sqft
        if comparables:
            avg_price_per_sqft = sum(comp["price_per_sqft"] for comp in comparables) / len(comparables)
        else:
            avg_price_per_sqft = 0
        
        result = {
            "success": True,
            "comparable_properties": comparables,
            "search_criteria": {
                "radius_miles": radius_miles,
                "max_results": max_results,
                "time_period_months": time_period_months
            },
            "average_price_per_sqft": round(avg_price_per_sqft, 2),
            "found_at": datetime.now().isoformat()
        }
        
        logger.info(f"Found {len(comparables)} comparable properties")
        return result
        
    except Exception as e:
        logger.error(f"Error finding comparable properties: {e}")
        return {"success": False, "error": str(e)}