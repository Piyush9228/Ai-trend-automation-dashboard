#  AI Trend Automation Dashboard

An AI-powered automation system that analyzes trending topics, generates summaries, and presents insights through an interactive Streamlit dashboard.

---

##  Features

*  Category-based trend analysis (AI, Politics, Business, Tech)
*  Automated data collection from external sources (API-based)
*  Text summarization for quick insights
*  Interactive dashboard using Streamlit
*  Visual analytics (likes distribution, metrics)
*  Auto-generated reports (DOCX format)
*  Historical data tracking
*  Fully automated pipeline (ready for scheduling)

---

##  Tech Stack

* **Python**
* **Streamlit** (Dashboard UI)
* **Pandas** (Data processing)
* **Requests / APIs** (Data collection)
* **python-docx** (Report generation)

---

##  Project Structure

```
twitter_ai_analyzer/
│
├── main.py
├── scraper.py
├── analyzer.py
├── summarizer.py
├── report_generator.py
├── email_sender.py
├── config.py
├── dashboard.py
├── history.csv
├── requirements.txt
└── reports/
```

---

##  Installation & Setup

### 1️ Clone the repository

```
git clone https://github.com/your-username/ai-trend-automation-dashboard.git
cd ai-trend-automation-dashboard
```

### 2️ Install dependencies

```
pip install -r requirements.txt
```

### 3️ Run the dashboard

```
python -m streamlit run dashboard.py
```

---

##  Dashboard Preview

* Select category (AI / Politics / Business / Tech)
* Run analysis
* View metrics:

  * Total Tweets
  * Top Likes
  * Average Likes
* Download generated report

---

##  Report Output

* Automatically generated `.docx` file
* Includes:

  * Original content
  * Summary
  * Engagement metrics

---

##  Configuration

Edit `config.py` to customize:

* Query keywords
* Tweet limit
* Minimum likes
* Report settings

---

##  Future Enhancements

*  Real-time API integration (Reddit / News API)
*  Cloud deployment (Streamlit Cloud)
*  Database integration (MongoDB / SQLite)
*  Email automation
*  Advanced analytics & filters

---

##  Resume Description

> Developed an AI-driven automation dashboard that analyzes trending topics, generates summaries, and provides interactive insights with automated reporting.

---

##  Contributing

Contributions are welcome! Feel free to fork this repo and improve it.

---

##  License

This project is open-source and available under the MIT License.

---

##  Support

If you found this useful, give it a ⭐ on GitHub!
