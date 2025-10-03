# AI agents for client CRM module

from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlesearch import GoogleSearchTools
from typing import Dict, List, Any, Optional
import logging

from .tools import (
    create_client_profile,
    update_client_profile,
    get_client_profile,
    add_client_interaction,
    match_properties_to_client,
    schedule_appointment,
    get_client_appointments
)

logger = logging.getLogger(__name__)

def create_client_profile_agent() -> Agent:
    """
    Create Client Profile Agent for managing client profiles and preferences.
    """
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="ClientProfileAgent",
        description="""You are a Client Profile Agent specialized in building and maintaining
        comprehensive client profiles for real estate CRM. Your role is to:
        - Create detailed client profiles with preferences and contact information
        - Update client information based on interactions and feedback
        - Track client engagement and interaction history
        - Provide client insights to other agents""",
        
        instructions="""When performing client profile management:
        - Always collect complete contact information (name, email, phone)
        - Record detailed property preferences (budget, location, type, features)
        - Track all client interactions with timestamps
        - Update engagement scores based on activity
        - Maintain accurate client segmentation data
        - Use web search to research market trends for client recommendations""",
        
        tools=[
            create_client_profile,
            update_client_profile,
            get_client_profile,
            add_client_interaction,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_matchmaker_agent() -> Agent:
    """
    Create Matchmaker Agent for property matching and recommendations.
    """
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="MatchmakerAgent",
        description="""You are a Matchmaker Agent specialized in connecting clients with
        suitable properties. Your role is to:
        - Analyze client preferences and requirements
        - Match properties based on budget, location, and features
        - Provide property recommendations with match scores
        - Explain why properties are good matches for clients""",
        
        instructions="""When performing property matching:
        - Always retrieve client profile before matching
        - Consider all client preferences (budget, location, type, features)
        - Calculate match scores based on multiple criteria
        - Provide detailed explanations for each match
        - Include property valuation and compliance data when available
        - Use web search to find additional property information
        - Present recommendations in order of match quality""",
        
        tools=[
            get_client_profile,
            match_properties_to_client,
            add_client_interaction,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_appointment_agent() -> Agent:
    """
    Create Appointment Agent for scheduling and managing client appointments.
    """
    agent = Agent(
        model=Gemini(id="gemini-2.0-flash"),
        markdown=True,
        name="AppointmentAgent",
        description="""You are an Appointment Agent specialized in scheduling and managing
        client appointments. Your role is to:
        - Schedule property viewings and consultations
        - Manage appointment calendars and availability
        - Send appointment reminders and confirmations
        - Track appointment outcomes and follow-ups""",
        
        instructions="""When managing appointments:
        - Always confirm client availability before scheduling
        - Provide clear appointment details (date, time, location)
        - Send appropriate reminders based on appointment type
        - Track appointment outcomes and client feedback
        - Use web search to find property information for viewings
        - Follow up after appointments to gather feedback""",
        
        tools=[
            schedule_appointment,
            get_client_appointments,
            add_client_interaction,
            DuckDuckGoTools(),
            GoogleSearchTools()
        ]
    )
    
    return agent

def create_all_crm_agents() -> Dict[str, Agent]:
    """
    Create all CRM agents.
    
    Returns:
        Dict containing all CRM agents
    """
    return {
        "client_profile_agent": create_client_profile_agent(),
        "matchmaker_agent": create_matchmaker_agent(),
        "appointment_agent": create_appointment_agent()
    }