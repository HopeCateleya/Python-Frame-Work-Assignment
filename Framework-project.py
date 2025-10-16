# cord19_explorer.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import streamlit as st

# -------------------------------
# Part 1: Data Loading & Exploration
# -------------------------------

# Load metadata.csv
df = pd.read_csv("metadata.csv", low_memory=False)

# Basic exploration
st.write("### Raw Data Preview")
st.write(df.head())
st.write("**Data Dimensions:**", df.shape)
st.write("**Column Types:**")
st.write(df.dtypes)
st.write("**Missing Values:**")
st.write(df.isnull().sum())

# -------------------------------
# Part 2: Data Cleaning & Preparation
# -------------------------------

# Drop columns with >50% missing values
missing_threshold = 0.5
df = df.loc[:, df.isnull().mean() < missing_threshold]

# Fill missing abstracts
df['abstract'] = df['abstract'].fillna("")

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(x.split()))

# -------------------------------
# Part 3: Data Analysis & Visualization
# -------------------------------

# Sidebar filters
st.sidebar.title("Filters")
year_range = st.sidebar.slider("Select year range", 2019, 2022, (2020, 2021))
filtered_df = df[df['year'].between(year_range[0], year_range[1])]

# Publications per year
st.write("### Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots()
year_counts.plot(kind='bar', ax=ax1)
ax1.set_xlabel("Year")
ax1.set_ylabel("Number of Publications")
st.pyplot(fig1)

# Top journals
st.write("### Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
top_journals.plot(kind='barh', ax=ax2)
ax2.set_xlabel("Number of Papers")
st.pyplot(fig2)

# Word cloud of titles
st.write("### Word Cloud of Titles")
title_text = " ".join(filtered_df['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(title_text)
fig3, ax3 = plt.subplots()
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# Source distribution
st.write("### Distribution by Source")
source_counts = filtered_df['source_x'].value_counts().head(10)
fig4, ax4 = plt.subplots()
source_counts.plot(kind='bar', ax=ax4)
ax4.set_xlabel("Source")
ax4.set_ylabel("Paper Count")
st.pyplot(fig4)

# -------------------------------
# Part 4: Data Sample
# -------------------------------

st.write("### Sample of Filtered Data")
st.dataframe(filtered_df[['title', 'journal', 'year', 'abstract_word_count']].head(10))

# -------------------------------
# Part 5: Documentation & Reflection
# -------------------------------

st.write("### Project Summary")
st.markdown("""
- **Goal**: Explore COVID-19 research trends using the CORD-19 metadata.
- **Steps**:
  - Loaded and cleaned metadata.csv
  - Extracted publication year and abstract word count
  - Visualized trends by year, journal, and title keywords
- **Challenges**:
  - Handling missing values and inconsistent date formats
  - Ensuring visual clarity in Streamlit
- **Learnings**:
  - Gained experience in data wrangling and interactive dashboards
  - Improved understanding of COVID-19 research landscape
""")
