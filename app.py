import streamlit as st
from textblob import TextBlob
import re
import pandas as pd

# Set page configuration for a modern look
st.set_page_config(
    page_title="Twitter Sentiment Analyzer",
    page_icon="🐦",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- CSS Styling for Modern UI ---
st.markdown("""
<style>
    /* Increase global text size for readability */
    p, li, span, label, .stMarkdown p {
        font-size: 1.6rem !important;
    }
    h1, .stHeadingContainer h1 { font-size: 4rem !important; }
    h2, .stHeadingContainer h2 { font-size: 3rem !important; }
    h3, .stHeadingContainer h3 { font-size: 2.5rem !important; }
    
    /* Target Text Area input, placeholder, Buttons and Tabs specifically */
    .stTextArea textarea {
        font-size: 1.4rem !important;
    }
    .stTabs [data-baseweb="tab"] p {
        font-size: 1.4rem !important;
        font-weight: bold !important;
    }
    .stButton button p {
        font-size: 1.5rem !important;
    }
    
    .positive-card {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #28a745;
        margin-bottom: 1rem;
    }
    .negative-card {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #dc3545;
        margin-bottom: 1rem;
    }
    .neutral-card {
        background-color: #e2e3e5;
        color: #383d41;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #6c757d;
        margin-bottom: 1rem;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --- Helper Functions ---
def clean_tweet(tweet):
    """
    Cleans the input tweet by removing URLs, mentions, hashtags, and punctuation.
    """
    tweet = tweet.lower() # Convert to lowercase
    tweet = re.sub(r'http\S+|www\S+|https\S+', '', tweet, flags=re.MULTILINE) # Remove URLs
    tweet = re.sub(r'\@\w+|\#', '', tweet) # Remove mentions and hashtags
    tweet = re.sub(r'[^\w\s]', '', tweet) # Remove punctuations
    return tweet.strip()

def analyze_sentiment(tweet):
    """
    Analyzes the sentiment of a given tweet using TextBlob.
    Returns sentiment label and polarity score.
    """
    cleaned_tweet = clean_tweet(tweet)
    analysis = TextBlob(cleaned_tweet)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0:
        sentiment = "Positive"
        emoji = "🟢"
    elif polarity < 0:
        sentiment = "Negative"
        emoji = "🔴"
    else:
        sentiment = "Neutral"
        emoji = "⚪"
        
    return cleaned_tweet, sentiment, polarity, emoji

# --- Sidebar ---
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/twitter--v1.png", width=60)
    st.title("About Project")
    st.markdown("""
    This is a **Twitter Sentiment Analysis** mini-project designed to classify tweets into **Positive**, **Negative**, or **Neutral** categories.
    
    ### 🚀 Features:
    - Text Preprocessing
    - Polarity Scoring using TextBlob
    - Beautiful UI with Streamlit
    - Bulk Analysis
    
    ### 🛠️ How to use:
    1. Enter a single tweet or multiple tweets (one per line).
    2. Click on **'Analyze Sentiment'**.
    3. View the color-coded results!
    """)
    st.caption("Built with ❤️ using Python & Streamlit")

# --- Main Area ---
st.title("🐦 Twitter Sentiment Analyzer")
st.markdown("Analyze the sentiment of tweets in real-time with an easy-to-use interface.")

st.divider()

# --- Tabs for Single vs Bulk Analysis ---
tab1, tab2 = st.tabs(["Single Tweet Analysis", "Bulk Analysis (Demo)"])

with tab1:
    st.subheader("Analyze a Single Tweet")
    
    # Input box
    user_input = st.text_area("Enter your tweet here:", 
                              placeholder="e.g., I absolutely love the new design of this app!",
                              height=100)
    
    if st.button("Analyze Sentiment", key="single"):
        if user_input.strip():
            with st.spinner("Analyzing..."):
                cleaned, sentiment, polarity, emoji = analyze_sentiment(user_input)
                
                # Display Results
                st.markdown("### Results")
                
                # Use custom CSS classes for cards based on sentiment
                card_class = f"{sentiment.lower()}-card"
                
                st.markdown(f"""
                <div class="{card_class}">
                    <h4>{emoji} {sentiment}</h4>
                    <p><strong>Original:</strong> {user_input}</p>
                    <p><strong>Cleaned:</strong> {cleaned}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Display Polarity Metrics
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(label="Polarity Score", value=f"{polarity:.2f}")
                with col2:
                    st.progress((polarity + 1) / 2) # Progress bar normalized from [-1, 1] to [0, 1]
                    st.caption("⬅️ Negative | Positive ➡️")
        else:
            st.warning("Please enter a tweet to analyze.")

with tab2:
    st.subheader("Analyze Multiple Tweets")
    st.markdown("Try out these demo tweets or paste your own list (one per line).")
    
    demo_tweets = "I love this phone!\nThis is the worst service ever.\nIt's okay, not great."
    bulk_input = st.text_area("Enter multiple tweets (one per line):", 
                              value=demo_tweets,
                              height=150)
                              
    if st.button("Analyze Multiple Tweets", key="bulk"):
        if bulk_input.strip():
            with st.spinner("Analyzing batch..."):
                tweets = bulk_input.split('\n')
                results = []
                
                pos_count, neg_count, neu_count = 0, 0, 0
                
                for t in tweets:
                    if t.strip():
                        cleaned, sentiment, polarity, emoji = analyze_sentiment(t)
                        results.append({
                            "Tweet": t,
                            "Sentiment": f"{emoji} {sentiment}",
                            "Polarity": round(polarity, 2)
                        })
                        
                        if sentiment == "Positive": pos_count += 1
                        elif sentiment == "Negative": neg_count += 1
                        else: neu_count += 1
                
                # Display Summary Metrics
                st.markdown("### Sentiment Summary")
                c1, c2, c3 = st.columns(3)
                c1.metric("Positive 🟢", pos_count)
                c2.metric("Negative 🔴", neg_count)
                c3.metric("Neutral ⚪", neu_count)
                
                st.divider()
                
                # Display Table
                df = pd.DataFrame(results)
                st.dataframe(df, use_container_width=True)
        else:
            st.warning("Please enter tweets to analyze.")
