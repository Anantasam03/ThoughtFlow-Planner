import streamlit as st
import wikipedia
import urllib.parse
import mysql.connector
import time
import pandas as pd

# --- DATABASE CONFIGURATION ---
DB_HOST = "localhost"
DB_USER = "root" 
DB_PASSWORD = ""
DB_NAME = "thoughtflow_db"

def get_db_connection():
    """Establishes and returns a connection to the MySQL database."""
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

def save_idea_to_db(category, idea_name, description):
    """Inserts a new idea into the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO saved_ideas (category, idea_name, description) VALUES (%s, %s, %s)"
    val = (category, idea_name, description)
    cursor.execute(sql, val)
    conn.commit()
    cursor.close()
    conn.close()

def fetch_saved_ideas():
    """Retrieves all saved ideas from the database."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM saved_ideas ORDER BY saved_at DESC")
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

def delete_idea_from_db(idea_id):
    """Deletes an idea from the database using its ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = "DELETE FROM saved_ideas WHERE id = %s"
    val = (idea_id,)
    cursor.execute(sql, val)
    conn.commit()
    cursor.close()
    conn.close()

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="ThoughtFlow Idea Planner", page_icon="💡", layout="wide")

# --- INITIALIZE SESSION STATE (The Memory) ---
if "idea_generated" not in st.session_state:
    st.session_state.idea_generated = False
if "current_summary" not in st.session_state:
    st.session_state.current_summary = ""

# --- SIDEBAR: VIEW, FILTER, DELETE & EXPORT ---
with st.sidebar:
    st.header("🗂️ Your Saved Ideas")
    try:
        saved_ideas = fetch_saved_ideas()
        
        if saved_ideas:
            # --- NEW: FILTERING LOGIC ---
            # 1. Get a list of unique categories currently in the database
            unique_categories = ["All Categories"] + list(set([item['category'] for item in saved_ideas]))
            
            # 2. Let the user choose a filter
            selected_filter = st.selectbox("🔍 Filter by Category:", unique_categories)
            
            # 3. Apply the filter
            if selected_filter == "All Categories":
                display_ideas = saved_ideas
            else:
                display_ideas = [item for item in saved_ideas if item['category'] == selected_filter]
            
            st.divider()

            # --- EXPORT TO CSV (Now respects the filter!) ---
            if display_ideas:
                df = pd.DataFrame(display_ideas)
                csv = df.to_csv(index=False).encode('utf-8')
                
                st.download_button(
                    label=f"📥 Download '{selected_filter}' as CSV",
                    data=csv,
                    file_name=f'thoughtflow_{selected_filter.replace(" ", "_").lower()}.csv',
                    mime='text/csv',
                )
                st.write("") # Adds a tiny bit of spacing

                # --- RENDER FILTERED IDEAS ---
                for item in display_ideas:
                    with st.expander(f"{item['idea_name']} ({item['category']})"):
                        st.write(item['description'])
                        st.caption(f"Saved on: {item['saved_at']}")
                        
                        if st.button("❌ Delete Idea", key=f"del_{item['id']}"):
                            delete_idea_from_db(item['id'])
                            st.rerun() 
            else:
                st.info(f"No ideas found for {selected_filter}.")
                
        else:
            st.info("No ideas saved yet. Start planning!")
            
    except mysql.connector.Error as err:
        st.error(f"Database connection failed. Is your MySQL server running? Error: {err}")

# --- MAIN APP ---
st.title("💡 ThoughtFlow: Smart Idea Planner")
st.write("Add your thoughts below, get automated suggestions, and save them to your database!")

# User Input Section
category = st.selectbox(
    "What category does your idea fall into?",
    ["Travel & Places", "Tech Project", "Reading/Books", "General"]
)

user_thought = st.text_input(f"Enter your idea for '{category}':")

# BUTTON 1: Generate 
if st.button("Generate Ideas & Resources"):
    if user_thought:
        st.session_state.idea_generated = True 
        try:
            st.session_state.current_summary = wikipedia.summary(user_thought, sentences=2)
        except Exception:
            st.session_state.current_summary = "No quick summary found, but it's a great idea!"
    else:
        st.error("Please enter an idea first!")

# Display the generated content
if st.session_state.idea_generated and user_thought:
    st.divider()
    
    st.subheader("📝 Brief Description")
    st.write(st.session_state.current_summary)

    st.subheader("📸 Visual Inspiration")
    image_term = urllib.parse.quote_plus(user_thought)
    image_url = f"https://loremflickr.com/600/400/{image_term}"
    st.image(image_url, caption=user_thought, use_container_width=True)

    st.subheader("🔗 Helpful Resources")
    search_query = urllib.parse.quote_plus(user_thought)
    
    if category == "Travel & Places":
        st.markdown(f"* **TripAdvisor:** [Search {user_thought}](https://www.tripadvisor.com/Search?q={search_query})")
        st.markdown(f"* **Google Maps:** [Explore {user_thought}](https://www.google.com/maps/search/{search_query})")
        st.markdown(f"* **Airbnb:** [Find stays in {user_thought}](https://www.airbnb.com/s/{search_query}/homes)")
        
    elif category == "Tech Project":
        st.markdown(f"* **GitHub:** [Find open source projects for {user_thought}](https://github.com/search?q={search_query})")
        st.markdown(f"* **Stack Overflow:** [Search questions about {user_thought}](https://stackoverflow.com/search?q={search_query})")
        
    else:
        st.markdown(f"* **Google Search:** [Learn more about {user_thought}](https://www.google.com/search?q={search_query})")

    # BUTTON 2: Save to Database 
    st.subheader("💾 Save Your Plan")
    if st.button("Save this idea to MySQL Database", key="save_btn"):
        try:
            save_idea_to_db(category, user_thought, st.session_state.current_summary)
            st.success("Successfully saved to your database!")
            st.balloons() 
            
            st.session_state.idea_generated = False 
            time.sleep(2) 
            st.rerun() 
            
        except Exception as err:
            st.error(f"Error saving to database: {err}")