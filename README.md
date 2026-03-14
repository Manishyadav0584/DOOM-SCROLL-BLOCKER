# DOOM-SCROLL-BLOCKER
# Focus Shield: The ML-Powered Doom-Scroll Blocker

Ever found yourself opening YouTube for a quick coding tutorial, only to snap out of a trance two hours later after watching 50 meme compilations? Yeah, me too. 

**Focus Shield** is my fix for that. It’s a real-time, Machine Learning-powered Chrome extension built to kill doom-scrolling. 

Instead of nuking entire websites (because let's face it, YouTube and Twitter *do* have incredibly useful educational content), Focus Shield actually reads the room. It uses a custom Natural Language Processing (NLP) model to analyze what's on your screen in real-time. If you're looking at a data engineering lecture, you're good to go. If you wander into a thread of pure brain-rot or celebrity drama, the shield goes up and blocks the page.

##  How It Works Under the Hood
I designed this with a clean, three-tier architecture:

1. **The Eyes (Chrome Extension):** A Manifest V3 extension that quietly monitors the DOM. It scrapes relevant text (like video titles or tweets) and fires off asynchronous requests to the local server.
2. **The Brain (Flask Backend):** A lightweight Python REST API that catches the text payload and feeds it to the machine learning agent.
3. **The Muscle (Machine Learning Pipeline):** - First, the text is converted into numbers using **TF-IDF** (Term Frequency-Inverse Document Frequency) to understand the context of the words.
   - Then, it passes through an **Ensemble Model** (a Voting Classifier). I combined Logistic Regression, Multinomial Naive Bayes, and a Support Vector Machine (LinearSVC) to make the final call on whether the content is educational or a distraction.

## Try It Out (Local Setup)

Want to run this yourself? Here is how to get the ML server and extension up and running.

### 1. Fire up the Machine Learning Server
Make sure you have Python installed, then open your terminal and run:

```bash
# Install the required dependencies
pip install flask flask-cors pandas scikit-learn joblib

# Train the NLP models and generate the .pkl files
python train.py  

# Start the local API server (runs on port 5000)
python app.py
