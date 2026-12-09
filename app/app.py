from pathlib import Path
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------
# PulseScope — Social Media Topic & Trend Intelligence
# ---------------------------------------------------------
st.set_page_config(
    page_title="PulseScope | Social Intelligence",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="expanded",
)

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "project.db"

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {
  --bg:#0a0f1c; --panel:#111a2b; --panel2:#151f33; --line:rgba(148,163,184,.14);
  --muted:#8b9bb4; --text:#edf3ff; --cyan:#4de2d0; --blue:#7896ff;
  --purple:#b69cff; --pink:#f28bb8; --green:#73dfaa;
}
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:radial-gradient(ellipse at 75% -10%, #1a2a4b 0%, #0a0f1c 43%); color:var(--text);}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stSidebar"] {background:#0c1423;border-right:1px solid var(--line);}
[data-testid="stSidebar"] * {color:var(--text);}
.block-container {padding-top:2.1rem;padding-bottom:3rem;max-width:1500px;}
h1,h2,h3 {font-family:'Manrope',sans-serif;letter-spacing:-.035em;color:var(--text);}
h1 {font-size:2.45rem!important;font-weight:800!important;}
h2 {font-size:1.5rem!important;font-weight:750!important;}
h3 {font-size:1.08rem!important;font-weight:700!important;}
p, label, .stCaption {color:var(--muted);}
div[data-testid="stMetric"] {background:linear-gradient(145deg,#17243a,#111a2b);border:1px solid var(--line);padding:18px 20px;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.12);}
div[data-testid="stMetricLabel"] {color:#9aabc5;font-size:.82rem;}
div[data-testid="stMetricValue"] {color:#f3f7ff;font-family:'Manrope';font-weight:800;}
div[data-testid="stMetricDelta"] {font-size:.78rem;}
div[data-testid="stPlotlyChart"] {background:#111a2b;border:1px solid var(--line);border-radius:16px;padding:8px;}
[data-testid="stDataFrame"] {border:1px solid var(--line);border-radius:14px;overflow:hidden;}
.stSelectbox, .stMultiSelect, .stDateInput {background:#111a2b;}
hr {border-color:var(--line);}
.pulse-brand {font-family:'Manrope';font-size:1.5rem;font-weight:800;letter-spacing:-.05em;color:#f5f8ff;}
.pulse-brand span {color:var(--cyan);}
.pulse-tag {font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;color:#7f91ad;font-weight:700;}
.hero {padding:25px 28px;border:1px solid rgba(110,150,255,.22);border-radius:22px;
background:linear-gradient(115deg,rgba(35,61,104,.68),rgba(18,29,49,.78) 55%,rgba(31,47,76,.55));
margin-bottom:22px;position:relative;overflow:hidden;}
.hero:after {content:"";position:absolute;width:230px;height:230px;border-radius:50%;right:-65px;top:-100px;
background:radial-gradient(circle,rgba(77,226,208,.2),transparent 70%);}
.hero-kicker {font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--cyan);font-weight:700;}
.hero-title {font-family:'Manrope';font-size:2.15rem;font-weight:800;letter-spacing:-.055em;color:#f5f8ff;margin:7px 0 5px;}
.hero-copy {color:#aab9d0;font-size:.94rem;max-width:760px;}
.section-kicker {color:var(--cyan);font-size:.68rem;text-transform:uppercase;letter-spacing:.16em;font-weight:800;margin-bottom:5px;}
.panel-title {font-family:'Manrope';font-weight:750;font-size:1.05rem;color:#eef4ff;margin-bottom:3px;}
.panel-sub {font-size:.78rem;color:#8b9bb4;margin-bottom:12px;}
.pill {display:inline-block;padding:5px 10px;border-radius:99px;background:rgba(77,226,208,.1);border:1px solid rgba(77,226,208,.22);color:#7ceadd;font-size:.72rem;font-weight:700;}
.note {background:rgba(120,150,255,.08);border:1px solid rgba(120,150,255,.2);padding:13px 16px;border-radius:13px;color:#b9c8e2;font-size:.84rem;}
[data-testid="stRadio"] label {padding:8px 10px;border-radius:10px;}
</style>
""", unsafe_allow_html=True)

# ---------- Data loading ----------
@st.cache_data
def load_tables(db_path: str):
    with sqlite3.connect(db_path) as conn:
        names = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", conn)["name"].tolist()
        data = {}
        for name in ["posts", "topics", "reps", "daily", "emerging", "forecasts", "metrics"]:
            if name in names:
                data[name] = pd.read_sql_query(f'SELECT * FROM "{name}"', conn)
    return data

def first_existing(df, candidates):
    return next((c for c in candidates if c in df.columns), None)

def style_fig(fig, height=330):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#aebbd0", size=11),
        margin=dict(l=12,r=12,t=24,b=12),
        legend=dict(bgcolor="rgba(0,0,0,0)", orientation="h", y=1.12, x=0),
        xaxis=dict(gridcolor="rgba(148,163,184,.10)", zerolinecolor="rgba(148,163,184,.10)"),
        yaxis=dict(gridcolor="rgba(148,163,184,.10)", zerolinecolor="rgba(148,163,184,.10)"),
    )
    return fig

def heading(kicker, title, subtitle=None):
    st.markdown(f'<div class="section-kicker">{kicker}</div><h2 style="margin:0 0 4px 0">{title}</h2>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="panel-sub">{subtitle}</div>', unsafe_allow_html=True)

def panel_title(title, subtitle=""):
    st.markdown(f'<div class="panel-title">{title}</div><div class="panel-sub">{subtitle}</div>', unsafe_allow_html=True)

if not DB_PATH.exists():
    st.error(f"Database not found: {DB_PATH}")
    st.info("Place project.db inside the project's data folder, then refresh this page.")
    st.stop()

try:
    tables = load_tables(str(DB_PATH))
    posts = tables["posts"].copy()
    topics = tables.get("topics", pd.DataFrame()).copy()
    reps = tables.get("reps", pd.DataFrame()).copy()
    daily = tables.get("daily", pd.DataFrame()).copy()
    emerging = tables.get("emerging", pd.DataFrame()).copy()
    forecasts = tables.get("forecasts", pd.DataFrame()).copy()
    metrics = tables.get("metrics", pd.DataFrame()).copy()
except Exception as e:
    st.error(f"Could not read project database: {e}")
    st.stop()

required = {"date", "topic", "sentiment"}
if not required.issubset(posts.columns):
    st.error(f"Posts table is missing required columns: {sorted(required - set(posts.columns))}")
    st.stop()

posts["date"] = pd.to_datetime(posts["date"], errors="coerce")
posts["topic"] = pd.to_numeric(posts["topic"], errors="coerce")
posts = posts.dropna(subset=["date", "topic"])
posts["topic"] = posts["topic"].astype(int)
if "confidence" in posts.columns:
    posts["confidence"] = pd.to_numeric(posts["confidence"], errors="coerce")

topic_name = {}
if not topics.empty and "topic" in topics.columns:
    name_col = first_existing(topics, ["name", "topic_name", "label"])
    if name_col:
        topic_name = dict(zip(pd.to_numeric(topics["topic"], errors="coerce"), topics[name_col].astype(str)))
posts["topic_name"] = posts["topic"].map(topic_name).fillna(posts["topic"].map(lambda x: f"Topic {x}"))

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown('<div class="pulse-brand">◉ Pulse<span>Scope</span></div><div class="pulse-tag">Social intelligence platform</div>', unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("WORKSPACE", ["Overview", "Topic Explorer", "Sentiment", "Trend Monitor", "Forecast Lab"], label_visibility="visible")
    st.markdown("---")
    st.markdown("**FILTER DATA**")
    min_date, max_date = posts["date"].min().date(), posts["date"].max().date()
    date_range = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    topic_options = sorted(posts.loc[posts["topic"] != -1, "topic_name"].dropna().unique().tolist())
    selected_topics = st.multiselect("Topics", topic_options, default=[])
    sentiment_options = sorted(posts["sentiment"].dropna().astype(str).unique().tolist())
    selected_sentiments = st.multiselect("Sentiment", sentiment_options, default=sentiment_options)
    st.markdown("---")
    st.markdown('<div class="pulse-tag">PROJECT DATASET</div><p style="font-size:.8rem;color:#91a2bd">Sentiment140 · English tweets<br>April–June 2009 · 100K sample</p>', unsafe_allow_html=True)
    st.caption("Research prototype · Experimental forecasting")

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    start_date = end_date = pd.Timestamp(date_range)
filtered = posts[(posts["date"] >= start_date) & (posts["date"] <= end_date + pd.Timedelta(days=1) - pd.Timedelta(seconds=1))]
filtered = filtered[filtered["sentiment"].astype(str).isin(selected_sentiments)]
if selected_topics:
    filtered = filtered[filtered["topic_name"].isin(selected_topics)]

# ---------- Header ----------
st.markdown(f"""
<div class="hero">
 <div class="hero-kicker">SOCIAL MEDIA · NLP · TREND INTELLIGENCE</div>
 <div class="hero-title">See the signal in the noise.</div>
 <div class="hero-copy">PulseScope discovers conversation themes, tracks public sentiment and explores emerging discussion patterns — turning social posts into an interpretable intelligence dashboard.</div>
</div>
""", unsafe_allow_html=True)

# ---------- Overview ----------
if page == "Overview":
    heading("Command center", "Social conversation at a glance", "A high-level view of the selected dataset and analysis window.")
    total = len(filtered)
    active_topics = filtered.loc[filtered["topic"] != -1, "topic"].nunique()
    outlier_share = (filtered["topic"].eq(-1).mean() * 100) if total else 0
    positive_share = (filtered["sentiment"].astype(str).str.lower().eq("positive").mean() * 100) if total else 0
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Posts analysed", f"{total:,}")
    c2.metric("Topics represented", f"{active_topics:,}")
    c3.metric("Positive sentiment", f"{positive_share:.1f}%")
    c4.metric("Unassigned posts", f"{outlier_share:.1f}%")
    st.markdown("")
    left,right = st.columns([1.35,1])
    with left:
        panel_title("Conversation leaders", "Most discussed topics in the current selection")
        top = filtered[filtered["topic"] != -1].groupby("topic_name").size().nlargest(10).reset_index(name="posts").sort_values("posts")
        if not top.empty:
            fig = px.bar(top, x="posts", y="topic_name", orientation="h", color="posts",
                         color_continuous_scale=["#31466c","#4de2d0"], labels={"topic_name":"","posts":"Posts"})
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(style_fig(fig, 390), use_container_width=True)
        else:
            st.info("No topic data for the selected filters.")
    with right:
        panel_title("Sentiment mix", "Distribution of model-predicted sentiment")
        sent = filtered["sentiment"].astype(str).value_counts().rename_axis("sentiment").reset_index(name="posts")
        if not sent.empty:
            fig = px.pie(sent, values="posts", names="sentiment", hole=.68,
                         color="sentiment", color_discrete_map={"positive":"#4de2d0","neutral":"#7896ff","negative":"#f28bb8"})
            fig.update_traces(textposition="outside", textinfo="percent", marker=dict(line=dict(color="#111a2b",width=3)))
            st.plotly_chart(style_fig(fig, 390), use_container_width=True)
    st.markdown("")
    panel_title("Latest activity", "Daily post volume across the selected date range")
    activity = filtered.groupby(filtered["date"].dt.date).size().reset_index(name="posts")
    activity.columns = ["date","posts"]
    if not activity.empty:
        fig = px.area(activity, x="date", y="posts")
        fig.update_traces(line=dict(color="#4de2d0",width=2), fillcolor="rgba(77,226,208,.12)")
        st.plotly_chart(style_fig(fig, 270), use_container_width=True)

# ---------- Topic Explorer ----------
elif page == "Topic Explorer":
    heading("Discovery workspace", "Explore what people are talking about", "Browse discovered topics and inspect representative posts.")
    valid_topics = topics.copy()
    if not valid_topics.empty and "topic" in valid_topics.columns:
        valid_topics = valid_topics[pd.to_numeric(valid_topics["topic"], errors="coerce") != -1]
        if selected_topics:
            valid_topics = valid_topics[valid_topics["name"].isin(selected_topics)] if "name" in valid_topics else valid_topics
        show_cols = [c for c in ["topic","name","count","keywords"] if c in valid_topics.columns]
        st.dataframe(valid_topics[show_cols].sort_values("count", ascending=False) if "count" in show_cols else valid_topics[show_cols],
                     use_container_width=True, hide_index=True)
    else:
        st.info("Topic metadata is not available.")
    st.markdown("---")
    topic_lookup = {v:k for k,v in topic_name.items()}
    chosen_name = st.selectbox("Inspect a topic", options=topic_options) if topic_options else None
    if chosen_name:
        chosen_id = int(topic_lookup[chosen_name])
        topic_posts = filtered[filtered["topic"] == chosen_id]
        a,b = st.columns(2)
        a.metric("Posts in selected topic", f"{len(topic_posts):,}")
        if not topics.empty and "keywords" in topics.columns:
            row = topics[pd.to_numeric(topics["topic"], errors="coerce") == chosen_id]
            b.metric("Topic ID", str(chosen_id))
            if not row.empty:
                st.markdown(f'<div class="note"><b>Keywords:</b> {row.iloc[0]["keywords"]}</div>', unsafe_allow_html=True)
        text_col = first_existing(topic_posts, ["text","post_text","content"])
        if text_col and not topic_posts.empty:
            st.markdown("**Sample posts**")
            for _, r in topic_posts.head(8).iterrows():
                st.markdown(f'<div class="note" style="margin:7px 0">{str(r[text_col])[:500]}</div>', unsafe_allow_html=True)
        else:
            st.info("No posts available for this topic under the current filters.")

# ---------- Sentiment ----------
elif page == "Sentiment":
    heading("Audience mood", "Sentiment intelligence", "Explore how the classifier labels conversation tone.")
    s1,s2,s3 = st.columns(3)
    counts = filtered["sentiment"].astype(str).str.lower().value_counts()
    n = max(len(filtered),1)
    s1.metric("Positive", f"{counts.get('positive',0):,}", f"{counts.get('positive',0)/n*100:.1f}%")
    s2.metric("Neutral", f"{counts.get('neutral',0):,}", f"{counts.get('neutral',0)/n*100:.1f}%")
    s3.metric("Negative", f"{counts.get('negative',0):,}", f"{counts.get('negative',0)/n*100:.1f}%")
    left,right = st.columns(2)
    with left:
        panel_title("Sentiment distribution", "Share of predictions")
        s = counts.rename_axis("sentiment").reset_index(name="posts")
        fig = px.pie(s, values="posts", names="sentiment", hole=.62,
                     color="sentiment", color_discrete_map={"positive":"#4de2d0","neutral":"#7896ff","negative":"#f28bb8"})
        st.plotly_chart(style_fig(fig,350), use_container_width=True)
    with right:
        panel_title("Sentiment by topic", "Top topics by volume")
        st_data = filtered[filtered["topic"] != -1].groupby(["topic_name","sentiment"]).size().reset_index(name="posts")
        top_names = filtered[filtered["topic"] != -1]["topic_name"].value_counts().head(8).index
        st_data = st_data[st_data["topic_name"].isin(top_names)]
        fig = px.bar(st_data, x="topic_name", y="posts", color="sentiment", barmode="stack",
                     color_discrete_map={"positive":"#4de2d0","neutral":"#7896ff","negative":"#f28bb8"})
        fig.update_layout(xaxis_tickangle=-25)
        st.plotly_chart(style_fig(fig,350), use_container_width=True)
    if "confidence" in filtered.columns:
        panel_title("Prediction confidence", "Distribution of model confidence scores")
        conf = filtered.dropna(subset=["confidence"])
        if not conf.empty:
            fig = px.histogram(conf, x="confidence", nbins=30, color_discrete_sequence=["#7896ff"])
            st.plotly_chart(style_fig(fig,260), use_container_width=True)
    st.markdown('<div class="note">Sentiment values are model predictions, not ground-truth labels. Interpret aggregate patterns as exploratory signals.</div>', unsafe_allow_html=True)

# ---------- Trend Monitor ----------
elif page == "Trend Monitor":
    heading("Trend intelligence", "Track topics through time", "Daily activity and the project's exploratory emerging-topic signal.")
    if not daily.empty:
        date_col = first_existing(daily, ["date"])
        topic_col = first_existing(daily, ["topic"])
        count_col = first_existing(daily, ["count","posts","post_count"])
        if date_col and topic_col and count_col:
            daily[date_col] = pd.to_datetime(daily[date_col], errors="coerce")
            daily[topic_col] = pd.to_numeric(daily[topic_col], errors="coerce")
            daily[count_col] = pd.to_numeric(daily[count_col], errors="coerce")
            d = daily.dropna(subset=[date_col,topic_col,count_col])
            d = d[(d[date_col] >= start_date) & (d[date_col] <= end_date + pd.Timedelta(days=1))]
            if selected_topics:
                ids = [k for k,v in topic_name.items() if v in selected_topics]
                d = d[d[topic_col].isin(ids)]
            else:
                ids = d[d[topic_col] != -1].groupby(topic_col)[count_col].sum().nlargest(6).index.tolist()
                d = d[d[topic_col].isin(ids)]
            d["topic_name"] = d[topic_col].map(topic_name).fillna("Topic " + d[topic_col].astype(int).astype(str))
            fig = px.line(d, x=date_col, y=count_col, color="topic_name", markers=True)
            fig.update_traces(line=dict(width=2))
            st.plotly_chart(style_fig(fig,420), use_container_width=True)
        else:
            st.warning("Daily table columns do not match the expected date/topic/count format.")
    else:
        st.info("Daily trend table is unavailable.")
    st.markdown("---")
    panel_title("Emerging topic watchlist", "Saved exploratory comparison of the first and last 7 days of the selected continuous block")
    if not emerging.empty:
        display_cols = [c for c in ["topic","name","prev_7d","last_7d","growth_pct","emerging"] if c in emerging.columns]
        em = emerging.copy()
        if selected_topics and "name" in em.columns:
            em = em[em["name"].isin(selected_topics)]
        if "growth_pct" in em.columns:
            em["growth_pct"] = pd.to_numeric(em["growth_pct"], errors="coerce")
            em = em.sort_values("growth_pct", ascending=False)
        st.dataframe(em[display_cols].head(20), use_container_width=True, hide_index=True)
    else:
        st.info("Emerging-topic results are unavailable.")

# ---------- Forecast Lab ----------
elif page == "Forecast Lab":
    heading("Forecast lab", "Experimental topic forecasting", "A prototype LSTM forecast using a short continuous historical window.")
    st.markdown('<div class="note">Research limitation: the source dataset contains substantial missing calendar dates. These forecasts are an implementation demonstration, not validated predictions of future social activity.</div>', unsafe_allow_html=True)
    if not forecasts.empty:
        f_topic = first_existing(forecasts, ["topic"])
        f_date = first_existing(forecasts, ["date"])
        f_lstm = first_existing(forecasts, ["lstm","forecast"])
        f_naive = first_existing(forecasts, ["naive"])
        f_ma = first_existing(forecasts, ["moving_avg","moving_average"])
        if f_topic and f_date and f_lstm:
            forecasts[f_date] = pd.to_datetime(forecasts[f_date], errors="coerce")
            forecasts[f_topic] = pd.to_numeric(forecasts[f_topic], errors="coerce")
            forecast_ids = sorted(forecasts[f_topic].dropna().astype(int).unique().tolist())
            id_to_name = {i:topic_name.get(i,f"Topic {i}") for i in forecast_ids}
            chosen_id = st.selectbox("Choose forecast topic", forecast_ids, format_func=lambda x:id_to_name[x])
            f = forecasts[forecasts[f_topic] == chosen_id].sort_values(f_date)
            fig = go.Figure()
            # Historical counts from daily table, when available
            if not daily.empty and {"date","topic","count"}.issubset(daily.columns):
                hist = daily[pd.to_numeric(daily["topic"],errors="coerce") == chosen_id].copy()
                hist["date"] = pd.to_datetime(hist["date"],errors="coerce")
                hist["count"] = pd.to_numeric(hist["count"],errors="coerce")
                hist = hist.dropna(subset=["date","count"]).sort_values("date").tail(20)
                if not hist.empty:
                    fig.add_trace(go.Scatter(x=hist["date"],y=hist["count"],mode="lines+markers",name="Historical",
                                             line=dict(color="#7896ff",width=2)))
            fig.add_trace(go.Scatter(x=f[f_date],y=pd.to_numeric(f[f_lstm],errors="coerce"),mode="lines+markers",
                                     name="LSTM · experimental",line=dict(color="#4de2d0",width=3,dash="dash")))
            if f_naive:
                fig.add_trace(go.Scatter(x=f[f_date],y=pd.to_numeric(f[f_naive],errors="coerce"),mode="lines+markers",
                                         name="Naive baseline",line=dict(color="#f28bb8",width=2,dash="dot")))
            if f_ma:
                fig.add_trace(go.Scatter(x=f[f_date],y=pd.to_numeric(f[f_ma],errors="coerce"),mode="lines+markers",
                                         name="Moving average",line=dict(color="#b69cff",width=2,dash="dot")))
            st.plotly_chart(style_fig(fig,420), use_container_width=True)
            st.dataframe(f, use_container_width=True, hide_index=True)
        else:
            st.warning("Forecast table does not contain the expected topic/date/lstm columns.")
    else:
        st.info("No forecast records found in the database.")
    if not metrics.empty:
        panel_title("Training diagnostics", "Training and validation values from the experimental model run")
        st.dataframe(metrics, use_container_width=True, hide_index=True)

# ---------- Footer ----------
st.markdown("---")
st.markdown(
    '<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:#71829d;font-size:.75rem">'
    '<span><b style="color:#9fb0ca">PulseScope</b> · Social Media Topic & Trend Intelligence</span>'
    '<span>BS Artificial Intelligence · Research prototype · Sentiment140 sample</span></div>',
    unsafe_allow_html=True
)

