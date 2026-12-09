# PulseScope
### See the signal in the noise.

**PulseScope — Social Media Topic & Trend Intelligence System** is an AI-powered project designed to analyze social media posts, discover meaningful topics, understand public sentiment, monitor emerging trends, and explore experimental future trends through time-series forecasting.

The project combines Natural Language Processing (NLP), machine learning, deep learning, and interactive data visualization in one system.

---

## Project Overview

Social media platforms generate large amounts of unstructured text every day. Understanding the discussions, opinions, and emerging topics hidden in this data can be challenging.

PulseScope addresses this challenge through an automated NLP pipeline that processes social media posts and transforms them into useful analytical insights.

The system performs:

- Text preprocessing and cleaning.
- Semantic text representation using Sentence-BERT.
- Automatic topic discovery using BERTopic.
- Sentiment classification using a transformer-based model.
- Historical topic trend monitoring.
- Emerging topic detection.
- Experimental LSTM-based trend forecasting.
- Interactive visualization through a Streamlit dashboard.

## Key Features

### 1. Data Preprocessing
- Text cleaning and normalization.
- URL, mention, and hashtag-symbol removal.
- HTML entity decoding.
- Duplicate and invalid record handling.
- Timestamp processing.

### 2. Topic Discovery
- Sentence-BERT embeddings.
- BERTopic-based topic modeling.
- HDBSCAN clustering.
- Automatic topic keyword extraction.
- Representative post identification.
- Topic exploration and interpretation.

### 3. Sentiment Analysis
- Transformer-based sentiment classification.
- Positive, negative, and neutral sentiment detection.
- Confidence score analysis.
- Baseline model evaluation.
- Fine-tuned DistilBERT comparison.

### 4. Trend Monitoring
- Daily topic activity tracking.
- Historical topic volume analysis.
- Emerging topic identification.
- Growth-based trend comparison.
- Topic-level trend visualization.

### 5. Experimental Trend Forecasting
- LSTM-based time-series forecasting.
- Historical topic count sequences.
- Multi-step forecasting.
- Forecast visualization for selected topics.

**Note:** Forecasting is experimental. The available dataset has limited continuous time-series coverage, so the forecasts should not be considered validated predictions.

### 6. Interactive Dashboard

PulseScope provides a Streamlit dashboard with five main sections:

| Dashboard section | Purpose |
|---|---|
| Overview | Project statistics and analytical summary |
| Topic Explorer | Explore discovered topics and representative posts |
| Sentiment | Analyze sentiment distribution |
| Trend Monitor | Examine historical and emerging trends |
| Forecast Lab | Explore experimental LSTM forecasts |

The dashboard uses Plotly for interactive visualizations and SQLite for structured data storage.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| NLP | Hugging Face Transformers |
| Text Embeddings | Sentence-BERT |
| Topic Modeling | BERTopic, HDBSCAN |
| Sentiment Analysis | Twitter-RoBERTa, DistilBERT |
| Deep Learning | TensorFlow, Keras, LSTM |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Database | SQLite |
| Testing | Pytest |
| Development | VS Code, Google Colab |

---

## Dataset

### Sentiment140

The primary dataset used in this project is Sentiment140, a publicly available Twitter sentiment dataset.

- Original dataset: 1.6 million tweets.
- Selected sample: 100,000 posts.
- Final cleaned records: 96,099.
- Language: English.
- Historical coverage: April 6, 2009 – June 25, 2009.

The original Sentiment140 dataset contains positive and negative labels.

### TweetEval

TweetEval's sentiment dataset is used for evaluating sentiment classification and fine-tuning a comparison model.

It provides three sentiment classes:

- Negative
- Neutral
- Positive

---

## Project Architecture

```text
Social Media Dataset
        |
        v
Data Preparation
        |
        v
Text Preprocessing
        |
        v
Sentence-BERT Embeddings
        |
        v
BERTopic Topic Modeling
        |
        +----------------------+
        |                      |
        v                      v
Topic Discovery         Sentiment Analysis
        |                      |
        +----------+-----------+
                   |
                   v
           Trend Monitoring
                   |
                   v
        Emerging Topic Detection
                   |
                   v
       Experimental LSTM Forecasting
                   |
                   v
             SQLite Database
                   |
                   v
          Streamlit Dashboard
                   |
                   v
          Interactive Insights
```

---

## Repository Structure

```text
trend_project/
│
├── app/
│   └── app.py
│
├── notebooks/
│   └── Jupyter notebooks for the project workflow
│
├── src/
│   ├── __init__.py
│   └── utils.py
│
├── tests/
│   └── test_utils.py
│
├── data/
│   └── Generated datasets and project database
│
├── models/
│   └── Trained machine learning models
│
├── verify_db.py
├── testing_log.md
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** Generated datasets, trained model files, and the SQLite database are excluded from Git tracking through `.gitignore`.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/abashaidri6/trend_project.git
```

### 2. Navigate to the Project

```bash
cd trend_project
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Prepare Project Data

The dashboard requires the generated SQLite database at:

```text
data/project.db
```

The database and generated datasets are not included in the Git repository. Run the project data-processing workflow to generate the required outputs, or place your prepared database in the expected location.

### 7. Run the Dashboard

```bash
streamlit run app/app.py
```

Open the local URL provided by Streamlit, normally:

```text
http://localhost:8501
```

---

## Testing

PulseScope includes unit tests and database verification.

### Run Unit Tests

```bash
python -m pytest -q
```

**Latest verified result:**

```text
5 passed
```

### Verify the Database

```bash
python verify_db.py
```

The database verification script checks the expected tables and their record counts.

### Manual Dashboard Testing

The following dashboard sections were manually checked:

- Overview
- Topic Explorer
- Sentiment
- Trend Monitor
- Forecast Lab

All five sections were confirmed working in the local environment.

For additional testing details, see [`testing_log.md`](testing_log.md).

---

## Current Project Results

| Component | Result |
|---|---|
| Original dataset | 1,600,000 posts |
| Final cleaned dataset | 96,099 posts |
| Sentence-BERT embedding dimensions | 384 |
| Discovered regular topics | 208 |
| Topic outliers | 38,306 |
| Sentiment classes | 3 |
| Sentiment baseline accuracy | 71.9% |
| Sentiment baseline macro F1 | 72.0% |
| Daily topic records | 9,984 |
| Emerging topics identified | 117 |
| Experimental forecast values | 30 |

These results describe the current experimental implementation and its evaluated dataset.

---

## Limitations

PulseScope has several limitations that should be considered when interpreting its results:

1. **Historical data coverage:** The dataset covers a limited historical period and contains missing calendar dates.
2. **Topic outliers:** BERTopic assigns some posts to an outlier category when they do not fit a discovered cluster.
3. **Sentiment classification:** Model performance depends on the quality and characteristics of the evaluation dataset.
4. **Emerging topic detection:** The growth threshold is provisional and requires further validation.
5. **LSTM forecasting:** The available continuous time-series history is too short for reliable forecasting validation.

The project is an academic prototype demonstrating an integrated social media intelligence pipeline, not a production-ready prediction platform.

---

## Future Improvements

- Integrate larger and more continuous social media datasets.
- Improve topic quality and outlier handling.
- Evaluate emerging trend detection using stronger validation methods.
- Perform chronological train-validation-test evaluation for forecasting.
- Experiment with more advanced time-series forecasting architectures.
- Support additional languages.
- Improve dashboard functionality and analytical reporting.
- Explore real-time social media data integration where permitted.

---

## Project Information

**Project Name:** PulseScope  
**Project Type:** BS Artificial Intelligence Final Year Project  
**Domain:** Artificial Intelligence, Natural Language Processing, Machine Learning, Deep Learning, and Data Analytics.

**GitHub Repository:**  
https://github.com/abashaidri6/trend_project

---

### Project Motto

**See the signal in the noise.**