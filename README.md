# 📈 OptionGPT
**GPT-Powered Unusual Option Flow Tracker**

A daily newsletter tool that automatically fetches, analyzes, categorizes, and emails unusual option flow data—powered by OpenAI’s GPT models.

---

### Table of Contents

- [🌟 Features](#-features)  
- [📂 Project Structure](#-project-structure)  
- [⚙️ Installation](#️-installation)  
- [🔧 Configuration](#-configuration)  
- [🚀 Usage](#-usage)  
  - [Run Normally](#run-normally)  
  - [Run in Mock Mode](#run-in-mock-mode)  
- [📬 Sample Report Preview](#-sample-report-preview)  
- [🧠 Future Plans](#-future-plans)  
- [🤝 Contributing](#-contributing)  
- [📄 License](#-license)  

---

## 🌟 Features

- 🤖 **GPT-Powered Analysis**  
  Summarizes each trade with key highlights, reasoning, and retail-investor insights.  
- 🏷️ **Automated Tagging**  
  Classifies flows into tags like `directional`, `high_volume`, `low_interest`.  
- 📊 **Sectioned Reports**  
  Organizes flows into Top Picks, Earnings Watch, Hidden Movers, Bear Radar.  
- 💌 **Email Reports**  
  Sends a styled, responsive HTML newsletter to arbitrary recipient lists.  
- 📅 **Earnings Integration**  
  Uses Finnhub API to flag flows for companies reporting earnings on that day.  
- 🌐 **Template Support**  
  - Tailwind CSS for styling  
  - Optional MJML for advanced email layouts  
- ✅ **Mock Mode**  
  Use sample data (`mock_data.py`) for offline development and testing.

---

---

## ⚙️ Installation

1. **Clone the repository**  
   ```bash
   git clone https://github.com/qijunhou/option-gpt-tracker.git
   cd option-gpt-tracker

2. **Create & activate a virtual environment**
   python3 -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
3. **Install dependencies**
   pip install -r requirements.txt
   npm install

## 🔧 Configuration
Copy config.py.example to config.py and fill in your credentials and preferences:
# config.py

# OpenAI settings
OPENAI_API_KEY    = "your-openai-key"
OPENAI_MODEL      = "gpt-3.5-turbo"  # or "gpt-4"

# Unusual Whales API
UNUSUAL_WHALES_API_KEY = "your-unusual-whales-key"

# Finnhub API (for earnings)
FINNHUB_API_KEY       = "your-finnhub-key"
MAX_TRADES            = 5

# Email settings
SENDER_EMAIL     = "your@gmail.com"<br>
APP_PASSWORD     = "your-email-app-password"  # Gmail App Password or SMTP password<br>
RECEIVER_EMAILS  = ["recipient1@example.com", "recipient2@example.com"] 

Run Normally
python main.py

This will:

    Fetch today's unusual option flows.

    Fetch today's earnings calendar.

    Use GPT to analyze & tag flows.

    Generate an HTML report.

    Email it to the configured recipients
