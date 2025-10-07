import streamlit as st
import datetime
from openai import OpenAI

# ==========================
# 🔑 API Setup
# ==========================
API_KEY = "your_api_key_here"  # Replace with your OpenAI API key
client = OpenAI(api_key=API_KEY)

# ==========================
# 🎒 Page Setup
# ==========================
st.set_page_config(page_title="Student AI Travel Planner", page_icon="🎒")
st.title("🎒 Student AI Travel Planner")

# ==========================
# 🌍 Predefined Destinations
# ==========================
predefined_itineraries = {
    "dubai": """
🏙️ **Top Attractions**
- Burj Khalifa  
- Dubai Mall  
- Desert Safari  
- Palm Jumeirah  
- Dubai Marina  

✈️ **Trip Summary**
Experience the glamour of Dubai with a mix of modern architecture, desert adventures, and vibrant nightlife. Perfect for students seeking a balance between fun, culture, and exploration.

📅 **3-Day Itinerary**
**Day 1:** Burj Khalifa, Dubai Mall, evening Fountain Show  
**Day 2:** Desert Safari adventure, Dubai Marina walk  
**Day 3:** Palm Jumeirah, Souk Madinat Jumeirah, shopping
""",
    "london": """
🏙️ **Top Attractions**
- Big Ben  
- Buckingham Palace  
- London Eye  
- British Museum  
- Tower Bridge  

✈️ **Trip Summary**
Explore the historic charm and modern vibe of London. From royal palaces to museums, students can enjoy a perfect blend of culture and creativity.

📅 **3-Day Itinerary**
**Day 1:** London Eye, Westminster Abbey, Big Ben  
**Day 2:** Buckingham Palace, British Museum  
**Day 3:** Tower Bridge, Thames River Cruise, shopping
""",
    "bangalore": """
🏙️ **Top Attractions**
- Lalbagh Botanical Garden  
- Cubbon Park  
- Vidhana Soudha  
- MG Road  
- Bangalore Palace  

✈️ **Trip Summary**
Known as the Garden City, Bangalore offers students greenery, great food, and tech culture — perfect for a relaxing yet productive trip.

📅 **3-Day Itinerary**
**Day 1:** Lalbagh Garden, Vidhana Soudha  
**Day 2:** Cubbon Park, Bangalore Palace  
**Day 3:** MG Road, Church Street Café hopping
""",
    "hyderabad": """
🏙️ **Top Attractions**
- Charminar  
- Golconda Fort  
- Ramoji Film City  
- Hussain Sagar Lake  
- Birla Mandir  

✈️ **Trip Summary**
Discover Hyderabad’s royal heritage and spicy cuisine — a cultural trip for curious students and food lovers alike.

📅 **3-Day Itinerary**
**Day 1:** Charminar, Laad Bazaar  
**Day 2:** Golconda Fort, Birla Mandir  
**Day 3:** Ramoji Film City or Hussain Sagar Lake
""",
    "mumbai": """
🏙️ **Top Attractions**
- Gateway of India  
- Marine Drive  
- Juhu Beach  
- Elephanta Caves  
- Colaba Causeway  

✈️ **Trip Summary**
Mumbai is India’s city of dreams — fast-paced, full of life, and perfect for students wanting both beaches and Bollywood.

📅 **3-Day Itinerary**
**Day 1:** Gateway of India, Colaba Causeway  
**Day 2:** Marine Drive, Elephanta Caves  
**Day 3:** Juhu Beach, Bandra nightlife
""",
    "paris": """
🏙️ **Top Attractions**
- Eiffel Tower  
- Louvre Museum  
- Notre-Dame Cathedral  
- Seine River Cruise  
- Montmartre  

✈️ **Trip Summary**
The City of Lights offers students romance, art, and café culture — a truly inspiring trip for young dreamers.

📅 **3-Day Itinerary**
**Day 1:** Eiffel Tower, Seine River Cruise  
**Day 2:** Louvre Museum, Notre-Dame Cathedral  
**Day 3:** Montmartre, shopping & local cafés
"""
}

# ==========================
# ✈️ User Inputs
# ==========================
destination = st.text_input("Destination", placeholder="e.g., Dubai")
start_date = st.date_input("Start date", datetime.date.today())
duration = st.number_input("Duration (days)", min_value=1, max_value=15, value=3)
budget = st.selectbox("Budget", ["tight", "moderate", "luxury"])
transport = st.selectbox("Preferred Transport", ["bus/train", "flight", "bike", "car"])
stay = st.text_input("Preferred Stay", placeholder="e.g., hostel, hotel, Airbnb")
interests = st.text_input("Interests", placeholder="e.g., food, monuments, shopping")

# ==========================
# 🚀 Generate Button
# ==========================
if st.button("Generate Itinerary"):
    if destination:
        st.info("✨ Creating your personalized student travel plan...")

        dest_key = destination.strip().lower()
        dest_title = destination.strip().title()

        try:
            # --- AI prompt ---
            prompt = f"""
            You are a friendly student travel planner.
            Plan a {duration}-day student trip to {dest_title}.
            Budget: {budget}, Transport: {transport}, Stay: {stay or "student hostel"},
            Interests: {interests or "local culture, sightseeing, and food"}.
            Include:
            1. 🏙️ Top attractions
            2. ✈️ A short trip summary
            3. 📅 Day-wise itinerary
            Keep it realistic, fun, and affordable.
            """

            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=900,
                temperature=0.8
            )

            ai_result = response.choices[0].message.content.strip()
            st.markdown(ai_result)
            st.success("✅ Your AI-generated travel plan is ready!")

        except Exception:
            # If API fails → use predefined or fallback
            if dest_key in predefined_itineraries:
                st.markdown(predefined_itineraries[dest_key])
                st.success("✅ Here's a sample travel plan for your destination!")
            else:
                st.markdown(f"""
🌍 **Travel Plan for {dest_title}**

✈️ It looks like our AI is currently busy,  
but here’s a sample travel plan you can imagine for your trip!

📅 **Suggested Activities**
- Visit local landmarks and cultural spots  
- Try street food and regional delicacies  
- Explore student hangout cafes or beaches  
- End the trip with a memorable sunset or night view  

Enjoy your adventure — make memories and travel smart! ✨
""")
                st.success("✅ Here's a quick student travel plan just for you!")