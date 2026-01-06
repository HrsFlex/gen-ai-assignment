# Urban Mobility Analytics & GenAI Insights Platform

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40-red.svg)
![Status](https://img.shields.io/badge/Status-Production-green.svg)

A beautiful, AI-powered analytics platform for NYC taxi trip data with real-time insights, interactive visualizations, and natural language querying.

## 🎯 Features

### 📊 Executive Dashboard
- Real-time KPIs (Revenue, Trips, Average Fare)
- Hourly demand vs. distance charts
- Revenue trend analysis
- Top pickup zone visualization

### 🗺️ Geospatial Intelligence
4 interactive map types:
- **Pickup Heatmap**: Density visualization
- **Scatter Plot**: Individual trips with fare/distance encoding
- **Time-based Activity**: Hour-by-hour slider
- **Revenue Hotspots**: Zone aggregation

### 🤖 AI Insights Assistant
- Powered by **Groq AI** (Llama 3.3 70B)
- Natural language queries
- Automatic SQL generation
- Data-driven recommendations
- Real-time analysis

### 📋 Data Explorer
- Interactive data table
- Column statistics & distributions
- Data quality metrics
- CSV export

## 🚀 Live Demo

**[View Live App](https://your-app.streamlit.app)** ← Deploy and add your link here

## 🛠️ Tech Stack

- **Frontend**: Streamlit with custom CSS (Glassmorphism UI)
- **Backend**: Python (OOP design)
- **Database**: SQLite for analytics queries
- **AI**: Groq API (Llama 3.3 70B)
- **Visualization**: Plotly, PyDeck
- **Data Processing**: Pandas, NumPy
- **Scalability**: PySpark ETL (for 100GB+ data)

## 📦 Installation

### Prerequisites
- Python 3.11+
- pip

### Setup

```bash
# Clone repository
git clone https://github.com/HrsFlex/gen-ai-assignment.git
cd gen-ai-assignment

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create .env file with:
GROQ_API_KEY=your_groq_api_key_here

# Run the app
streamlit run app.py
```

## 🌐 Deployment (Streamlit Cloud)

1. **Fork this repository**
2. **Go to** [share.streamlit.io](https://share.streamlit.io)
3. **Connect** your GitHub account
4. **Select** this repository
5. **Set main file**: `app.py`
6. **Add Secrets**:
   ```toml
   GROQ_API_KEY = "gsk_your_groq_key_here"
   ```
7. **Deploy!**

The app uses a sample dataset (50k rows) for cloud deployment. Full dataset (1.6 GB) works locally.

## 📊 Dataset

- **Source**: NYC Taxi & Limousine Commission
- **Period**: January 2016
- **Size**: 1.6 GB (local) / 12 MB sample (cloud)
- **Records**: ~10M trips (local) / 50k (cloud)

## 🎨 UI Design

- **Dark Theme** with glassmorphism effects
- **Purple-gradient** color scheme
- **Animated** hover states & transitions
- **Responsive** layouts
- **Custom scrollbars**

## 📁 Project Structure

```
├── app.py                     # Main Streamlit app
├── mobility_analytics.py      # Data processing (OOP)
├── database_manager.py        # SQLite analytics layer
├── genai_assistant.py         # Multi-provider AI client
├── spark_etl.py              # PySpark scalable ETL
├── create_sample_dataset.py  # Dataset sampling script
├── requirements.txt          # Dependencies
├── dataset_sample.csv        # Sample data (cloud)
├── .streamlit/
│   └── config.toml           # Theme configuration
└── README.md
```

## 🤖 AI Integration

Supports multiple providers with automatic fallback:
1. **Groq** (Primary - Free tier)
2. **DeepSeek** (Fallback)
3. **OpenAI** (Fallback)
4. **Mock mode** (No API)

## 📈 Features Roadmap

- [ ] User authentication
- [ ] PDF report export
- [ ] Real-time data streaming
- [ ] Custom alert system
- [ ] Multi-city support
- [ ] Advanced ML models

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

## 📄 License

MIT License - feel free to use this project for learning or portfolio purposes.

## 👤 Author

**Harsh Kumar**
- GitHub: [@HrsFlex](https://github.com/HrsFlex)

## 🙏 Acknowledgments

- NYC TLC for the dataset
- Streamlit for the framework
- Groq for free LLM API
- Plotly for visualizations

---

**⭐ Star this repo if you find it helpful!**
