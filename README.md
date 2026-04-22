# 🐦 Twitter Sentiment Analyzer

A modern, fast, and visually appealing web application built using **Python** and **Streamlit** that evaluates the sentiment (Positive, Negative, or Neutral) of tweets. 

This project was built to demonstrate natural language processing concepts using **TextBlob** with an emphasis on a clean and accessible user interface, making it perfect for mini-project showcases.

---

## 🌟 Features

- **Real-Time Analysis:** Instantly analyze text and see sentiment results.
- **Robust Text Preprocessing:** Automatically lowercases text and removes URLs, @mentions, hashtags, and punctuation to ensure accurate sentiment scoring.
- **Bulk Processing Mode:** Paste multiple lines of text (like multiple tweets) to process them all at once!
- **Data Table & Summary:** Get a visual summary of sentiment groupings (counts) and a structured data frame of your batched results.
- **Visual Feedback:** Color-coded result cards (🟢 Green for Positive, 🔴 Red for Negative, ⚪ Grey for Neutral) and a dynamic polarity progress bar.

---

## 🛠️ Tech Stack

- **[Python 3.x](https://www.python.org/):** Core programming language.
- **[Streamlit](https://streamlit.io/):** For building the beautiful front-end user interface.
- **[TextBlob](https://textblob.readthedocs.io/):** For Natural Language Processing (NLP) and Polarity scoring.
- **[Pandas](https://pandas.pydata.org/):** For data structure management and tabular display.

---

## 🚀 Installation & Setup

Follow these steps to run the application on your local machine:

### 1. Clone the repository
```bash
git clone https://github.com/your-username/twitter-sentiment-analyzer.git
cd twitter-sentiment-analyzer
```
*(Note: Replace the URL above with your actual repository link when you upload this).*

### 2. Install the required libraries
You can install all the necessary dependencies in one go:
```bash
pip install streamlit textblob pandas
```

### 3. Run the Streamlit Application
Start the local web server by running:
```bash
streamlit run app.py
```

### 4. View the App
Your browser should automatically open the app at `http://localhost:8501`.

---

## 🧪 Testing the App

Here are a few sample inputs you can use to test the polarity scoring:

- **🟢 Positive:** `"Just got my new phone and I am absolutely in love with it! 😍 The camera quality is insanely good."`
- **🔴 Negative:** `"This is honestly the worst service I have ever experienced. My flight was delayed 4 hours with ZERO communication. 😡"`
- **⚪ Neutral:** `"I just read an article about the new AI developments. It seems interesting, but only time will tell."`

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute.

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).
