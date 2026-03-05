import streamlit as st
import json

# Import agents
from travel_agents import coordinator_agent

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Multi-Agent Travel Planner")

st.markdown(
"""
This AI system uses multiple agents to generate a travel plan:

• Trip Understanding Agent  
• RAG Travel Advisor  
• Budget Planner  
• Geo Routing Agent
"""
)

# User Input
user_query = st.text_area(
    "Describe your travel plan",
    placeholder="Example: I want to visit Paris for 5 days with my partner and explore cultural places."
)

if st.button("Generate Travel Plan"):

    if user_query.strip() == "":
        st.warning("Please enter a travel query.")
    else:

        with st.spinner("AI agents are planning your trip..."):

            result = coordinator_agent(user_query)

        st.success("Travel Plan Generated!")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📍 Trip Understanding")

            st.json(result["trip_information"])

            st.subheader("💰 Budget Plan")

            st.write(result["budget_plan"])

        with col2:

            st.subheader("🧳 Travel Advice")

            st.write(result["travel_advice"])

            st.subheader("🗺️ Itinerary")

            st.json(result["itinerary"])