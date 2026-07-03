# 🏅 Olympics Data Analyzer

A comprehensive Streamlit application that analyzes 120+ years of Olympic Games data, providing interactive visualizations for medal tallies, country performance, athlete statistics, and historical trends.

## 🎯 Features

- **Medal Tally**: View overall and filtered medal counts by year and country
- **Overall Analysis**: Top statistics, participation trends, events-per-sport heatmap, most successful athletes
- **Country-wise Analysis**: Medal trends, sport excellence heatmap, top athletes per country
- **Athlete-wise Analysis**: Age distributions, weight vs height scatter plots, gender participation trends
- **Interactive Visualizations**: Plotly charts, Seaborn heatmaps, distribution plots

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Matplotlib, Seaborn

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- **Dataset files** (see below)

## 📥 Dataset Setup

This application requires the **120 Years of Olympic History** dataset from Kaggle.

### Download Steps:

1. Go to [Kaggle: 120 Years of Olympic History](https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results)
2. Create a free Kaggle account if you don't have one
3. Click "Download" to get the dataset
4. Extract and place the following files in the project root directory:
   - **`athlete_events.csv`** (~40MB) — Main dataset with 271,116 athlete records
   - **`noc_regions.csv`** — NOC to country/region mapping (already included)

> ⚠️ The `athlete_events.csv` file is required but not included in the repository due to its size. The app will show download instructions if the file is missing.

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Olympics-Data-Analyzer
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add Dataset

Download `athlete_events.csv` from Kaggle (see Dataset Setup above) and place it in the project root.

### 5. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
Olympics-Data-Analyzer/
├── app.py              # Main Streamlit application
├── helper.py           # Data analysis helper functions
├── preprocessor.py     # Data preprocessing pipeline
├── athlete_events.csv  # Olympic athletes dataset (download from Kaggle)
├── noc_regions.csv     # NOC to region mapping
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## 📊 Analysis Details

### Medal Tally
Filter by year and/or country to see medal counts (Gold, Silver, Bronze, Total).

### Overall Analysis
- **Top Statistics**: Editions, cities, sports, events, athletes, nations
- **Participation Trends**: Nations, events, and athletes over time
- **Events per Sport**: Heatmap showing how events grew across sports
- **Most Successful Athletes**: Top 15 medalists, filterable by sport

### Country-wise Analysis
- **Medal Trends**: Year-by-year medal count for any country
- **Sport Excellence**: Heatmap showing which sports a country excels in
- **Top Athletes**: Most successful athletes from selected country

### Athlete-wise Analysis
- **Age Distribution**: Overall and by medal type
- **Gold Medalist Age by Sport**: Age distribution across different sports
- **Weight vs Height**: Scatter plot colored by medal, shaped by gender
- **Gender Participation**: Men vs Women participation over the years

## 🚀 Deployment (Streamlit Cloud)

### Step-by-Step:

1. **Push to GitHub**: Push your project to a GitHub repository
   - **Important**: Add `athlete_events.csv` to your repo, or use Git LFS for large files

2. **Go to Streamlit Cloud**: Visit [share.streamlit.io](https://share.streamlit.io)

3. **Deploy**:
   - Click "New app"
   - Select your GitHub repository
   - Set the main file path to `app.py`
   - Click "Deploy"

### Using Git LFS for Large Files:

```bash
# Install Git LFS
git lfs install

# Track the large CSV file
git lfs track "athlete_events.csv"

# Add and commit
git add .gitattributes
git add athlete_events.csv
git commit -m "Add dataset with LFS"
git push
```

### Alternative: Upload via Kaggle API

If you don't want to include the dataset in the repo, you can add a setup script:

```python
# Add to top of app.py to auto-download
import kaggle
kaggle.api.dataset_download_files('heesoo37/120-years-of-olympic-history-athletes-and-results', unzip=True)
```

> Note: This requires a `kaggle.json` API key file.

## ⚠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| `athlete_events.csv not found` | Download from Kaggle (see Dataset Setup) |
| `FutureWarning: pd.get_dummies` | Already fixed in `preprocessor.py` (uses `dtype=int`) |
| Slow loading | Normal on first run — data is cached after initial load |
| Port in use | Run `streamlit run app.py --server.port 8502` |
| Memory issues | Reduce plot sizes or filter data more aggressively |

## 📝 License

This project is open source. Use and modify as needed.

---

Built with ❤️ using Streamlit, Plotly & Seaborn | Data from [Kaggle](https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results)