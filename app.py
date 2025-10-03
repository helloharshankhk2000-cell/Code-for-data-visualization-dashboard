import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Cafe Customer Data Dashboard")

# Upload CSV file
uploaded_file = st.file_uploader("Upload your cafe customer CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.sidebar.header("Filters")
    rfm_filter = st.sidebar.multiselect(
        "Select RFM Categories",
        options=df['RFM Category'].unique(),
        default=df['RFM Category'].unique()
    )
    filtered_df = df[df['RFM Category'].isin(rfm_filter)]

    st.header("Customer Overview")

    st.write(f"Total customers: {filtered_df.shape[0]}")
    st.write(f"Total revenue from selected customers: ${filtered_df['Total Spend Till Date'].sum():,.2f}")

    # Pie chart of RFM categories
    fig1 = px.pie(
        filtered_df['RFM Category'].value_counts().reset_index(),
        names='index',
        values='RFM Category',
        title="Customer Distribution by RFM Category"
    )
    st.plotly_chart(fig1)

    # Histogram of total spend
    fig2 = px.histogram(
        filtered_df,
        x='Total Spend Till Date',
        nbins=30,
        title="Distribution of Total Spend Till Date",
        labels={"Total Spend Till Date": "Total Spend ($)"}
    )
    st.plotly_chart(fig2)

    # Visits over last visit dates (timeline)
    filtered_df['Last Visit Date'] = pd.to_datetime(filtered_df['Last Visit Date'])
    visits_over_time = filtered_df.groupby('Last Visit Date').size().reset_index(name='Visits')

    fig3 = px.bar(
        visits_over_time,
        x='Last Visit Date',
        y='Visits',
        title="Number of Visits Over Time"
    )
    st.plotly_chart(fig3)

    # Scatter plot Total Spend vs Number of Visits
    fig4 = px.scatter(
        filtered_df,
        x='Number of Visits',
        y='Total Spend Till Date',
        color='RFM Category',
        title="Total Spend vs Number of Visits",
        labels={"Number of Visits": "Visits", "Total Spend Till Date": "Spend ($)"}
    )
    st.plotly_chart(fig4)

else:
    st.info("Please upload your customer CSV file to see the dashboard.")
