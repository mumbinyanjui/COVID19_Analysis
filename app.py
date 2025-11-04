import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Title and description
st.title("📚 COVID-19 Research Dashboard")
st.write("Explore COVID-19 research papers from the CORD-19 dataset")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv('metadata.csv')

df = load_data()

# Filter for year
year = st.slider("Select publication year", 2019, 2025, 2020)
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
filtered = df[df['year'] == year]

st.write(f"### Papers published in {year}: {len(filtered)}")

# Visualization: top journals
top_journals = filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
st.pyplot(fig)

# Word cloud
text = ' '.join(filtered['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig, ax = plt.subplots()
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis('off')
st.pyplot(fig)

# Show sample data
st.write("### Sample Data")
st.dataframe(filtered.head())
