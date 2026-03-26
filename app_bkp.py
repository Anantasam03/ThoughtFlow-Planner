import streamlit as st
import wikipedia
import urllib.parse

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="ThoughtFlow Idea Planner", page_icon="💡")

st.title("💡 ThoughtFlow: Smart Idea Planner")
st.write("Add your thoughts below, and let's build a plan around them!")

# --- USER INPUT SECTION ---
# 1. Category Selection
category = st.selectbox(
    "What category does your idea fall into?",
    ["Travel & Places", "Tech Project", "Reading/Books", "General"]
)

# 2. The Idea
user_thought = st.text_input(f"Enter your idea for '{category}' (e.g., Paris, Machine Learning, etc.):")

# --- GENERATION SECTION ---
if st.button("Generate Ideas & Resources"):
    if user_thought:
        st.divider()
        
        # 1. Fetch Description using Wikipedia
        st.subheader("📝 Brief Description")
        try:
            # Get a 2-sentence summary from Wikipedia
            summary = wikipedia.summary(user_thought, sentences=2)
            st.write(summary)
        except wikipedia.exceptions.DisambiguationError as e:
            st.warning(f"Your idea is a bit broad. Did you mean one of these? {e.options[:5]}")
        except wikipedia.exceptions.PageError:
            st.info("We couldn't find a Wikipedia page for this, but keep planning!")

        # 2. Fetch an Image using LoremFlickr (Free, no API key needed)
        st.subheader("📸 Visual Inspiration")
        # Format the search term for the URL
        image_term = urllib.parse.quote_plus(user_thought)
        image_url = f"https://loremflickr.com/600/400/{image_term}"
        st.image(image_url, caption=user_thought, use_container_width=True)

        # 3. Third-Party Helpful Links based on Category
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

        # 4. Social Media Sharing
        st.subheader("🌐 Share Your Idea")
        tweet_text = urllib.parse.quote_plus(f"I'm currently planning and researching about: {user_thought}! 🚀")
        twitter_link = f"https://twitter.com/intent/tweet?text={tweet_text}"
        
        st.markdown(f"[**🐦 Share this idea on Twitter (X)**]({twitter_link})")

    else:
        st.error("Please enter an idea first!")