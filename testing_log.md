# PulseScope — Testing & Validation Log

**Project:** PulseScope — Social Media Topic & Trend Intelligence System  
**Tagline:** See the signal in the noise.  
**Testing date:** 9 December 2026  
**Status:** Core tests passed; experimental forecasting limitations documented.

---

## 1. Unit Testing

**Testing framework:** pytest  
**Test file:** `tests/test_utils.py`

Command executed:

```powershell
python -m pytest -q
```

Result:

| Test result | Status |
|---|---|
| Total tests | 5 |
| Passed | 5 |
| Failed | 0 |
| Execution time | 0.76 seconds |

**Outcome:** All five unit tests passed.

The tests cover text cleaning and time-series window preparation, including HTML entity handling and future-data separation.

---

## 2. Database Verification

**Database:** `data/project.db`  
**Verification script:** `verify_db.py`

Command executed:

```powershell
python verify_db.py
```

Results:

| Database table | Records | Status |
|---|---:|---|
| posts | 96,099 | Passed |
| topics | 208 | Passed |
| reps | 624 | Passed |
| daily | 9,984 | Passed |
| emerging | 208 | Passed |
| forecasts | 30 | Passed |
| metrics | 2 | Passed |

**Outcome:** Database found successfully. All seven expected tables were verified.

---

## 3. Dataset Validation

**Dataset:** Sentiment140  
**Original records:** 1,600,000  
**Processed sample:** 100,000  
**Final cleaned records:** 96,099

| Validation check | Result |
|---|---|
| Valid timestamps in original dataset | 1,600,000 |
| Invalid timestamps | 0 |
| Processed sample records | 100,000 |
| Final cleaned records | 96,099 |
| Missing values in final cleaned data | 0 |
| Duplicate posts after cleaning | 0 |
| Observed dates | 48 |
| Date range | 6 April – 25 June 2009 |

**Data limitation:** The dataset contains 48 observed dates, with 33 missing calendar dates. The longest continuous period identified was 14 days.

This limits the reliability of continuous time-series forecasting.

---

## 4. Topic Modeling Evaluation

**Model:** BERTopic  
**Embedding model:** all-MiniLM-L6-v2  
**Embedding dimensions:** 384  
**Final selected experiment:** Experiment 5  
**Parameters:** min_cluster_size = 75, min_samples = 3

### Experiment comparison

| Experiment | Topics | Outliers | Silhouette | Manual coherence |
|---|---:|---:|---:|---:|
| 1 | 269 | 43.42% | 0.5306 | 73.33% |
| 2 | 277 | 42.10% | 0.5000 | 80.00% |
| 3 | 148 | 40.98% | 0.4823 | 86.67% |
| 4 | 200 | 40.96% | 0.4906 | 86.67% |
| 5 | 208 | 39.86% | 0.4829 | 93.33% |

**Selection rationale:** Experiment 5 achieved the highest manual coherence among the evaluated experiments and the lowest outlier percentage.

Manual coherence was assessed on the top 15 topics only. It is not a formal coherence score for all topics.

**Final output:**
- 208 regular topics discovered.
- 57,793 posts assigned to regular topics.
- 38,306 posts classified as outliers.

---

## 5. Sentiment Analysis Evaluation

### Baseline model

**Model:** cardiffnlp/twitter-roberta-base-sentiment-latest  
**Evaluation dataset:** TweetEval sentiment test set  
**Test records:** 12,284

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Negative | 0.683 | 0.810 | 0.741 |
| Neutral | 0.754 | 0.657 | 0.702 |
| Positive | 0.713 | 0.721 | 0.717 |

| Overall metric | Score |
|---|---:|
| Accuracy | 0.719 |
| Macro F1-score | 0.720 |
| Weighted F1-score | 0.718 |

### Fine-tuned comparison model

**Model:** DistilBERT  
**Training dataset:** TweetEval

| Metric | Result |
|---|---:|
| Training epochs | 2 |
| Final training loss | 0.487685 |
| Final validation loss | 0.629353 |
| Test accuracy | 0.6973 |
| Test macro F1-score | 0.6960 |
| Test evaluation loss | 0.704207 |

**Outcome:** The baseline Twitter-RoBERTa model was retained for the main sentiment-labeling pipeline.

### Sentiment distribution

| Sentiment | Posts | Percentage |
|---|---:|---:|
| Positive | 37,588 | 39.11% |
| Negative | 33,608 | 34.97% |
| Neutral | 24,903 | 25.91% |

The sentiment model labeled 96,099 cleaned posts.

---

## 6. Trend Monitoring Evaluation

Daily topic counts were generated after excluding topic -1 (outliers).

| Metric | Result |
|---|---:|
| Observed dates | 48 |
| Regular topics | 208 |
| Daily topic records | 9,984 |
| Previous seven-day volume | 10,763 |
| Latest seven-day volume | 17,544 |
| Emerging topic threshold | 50% growth |
| Minimum volume threshold | 30 |
| Emerging topics identified | 117 |

The emerging-topic threshold was compared at 25%, 50%, and 100% growth. The results were 154, 117, and 49 topics respectively.

**Limitation:** The threshold is provisional and has not been validated against an independent benchmark.

---

## 7. Experimental LSTM Forecasting

**Model:** LSTM  
**Input window:** 7 days  
**Forecast horizon:** 3 days  
**Topics selected:** Top 10  
**Training epochs:** 100  
**Batch size:** 8  
**Optimizer:** Adam  
**Learning rate:** 0.001

| Metric | Result |
|---|---:|
| Training loss (MAE) | 0.187946 |
| Validation loss (MAE) | 0.198450 |
| Trainable parameters | 1,203 |

The model generated 30 forecast values for 10 topics over three future dates.

**Important limitations:**

- Only 14 continuous days were used for this experimental forecasting attempt.
- The validation split used overlapping windows and random splitting.
- No reliable chronological holdout evaluation was performed.
- Actual observations for the forecast dates were unavailable.

**Conclusion:** The LSTM demonstrates an implemented forecasting pipeline, but its predictions are experimental and must not be presented as validated or production-ready forecasts.

---

## 8. Dashboard Manual Testing

**Framework:** Streamlit  
**Application:** PulseScope dashboard  
**File:** `app/app.py`

Command executed:

```powershell
streamlit run app/app.py
```

The application was opened locally and manually checked.

| Dashboard section | Test result |
|---|---|
| Overview | Working |
| Topic Explorer | Working |
| Sentiment | Working |
| Trend Monitor | Working |
| Forecast Lab | Working |

Additional checks:
- Dashboard starts successfully.
- SQLite database is accessible.
- Dashboard pages render.
- Charts and displayed data load.
- Experimental forecast section is available.

**Outcome:** Dashboard confirmed working through manual testing.

---

## 9. Final Testing Summary

| Testing area | Final status |
|---|---|
| Unit testing | Passed |
| Dataset validation | Passed |
| Database verification | Passed |
| Topic modeling evaluation | Completed |
| Sentiment model evaluation | Completed |
| Trend monitoring | Completed |
| LSTM forecasting | Experimental |
| Dashboard manual testing | Passed |

### Overall Conclusion

PulseScope successfully implements an end-to-end social media intelligence pipeline, including data preprocessing, topic discovery, sentiment classification, trend monitoring, experimental forecasting, database storage, and interactive visualization.

Core unit tests, database verification, and dashboard manual checks were successful.

However, forecasting reliability remains limited by the short continuous time-series history and the absence of a proper chronological holdout evaluation. These limitations are documented to ensure that experimental results are not misrepresented.

**Project testing status:** Core implementation tested successfully; forecasting requires further validation.
