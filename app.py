import streamlit as st 
import pandas as pd




from functions import (
    set_chart_style,
    get_average_rentals,
    get_total_rental,
    get_peak_hour,
    get_registered_percentage,
    get_yearly_rentals,
    plot_yearly_rentals,
    get_hourly_rentals,
    plot_hourly_rentals,
    get_seasonal_rentals,
    plot_seasonal_rentals,
    get_user_rentals,
    get_weather_rentals,
    plot_user_and_weather,
    pie_chart,
    get_insights,
    plot_temperature_vs_rentals,
    plot_weekday_hour_heatmap
)
st.set_page_config(
    page_title="Bike Sharing Dashboard",
    page_icon="🚲",
    layout="wide"
)
#################### Cards ####################3
st.title('Bike Sharing Dashboard')
st.caption('Explore bike rental patterns and user behavior')
data = pd.read_csv('hour.csv')
set_chart_style()
###### side bar
st.sidebar.header('Filters')
selected_year = st.sidebar.selectbox(
    'Select Years',
    options =[2011 ,2012 , 'All Years']
)
if selected_year == 'All Years':
    filtered_data = data.copy()
else:
    year_value = selected_year - 2011
    filtered_data = data[data['yr'] ==  year_value]

#########
selected_season = st.sidebar.selectbox(
    "Select Season",
    ["All Seasons", "Spring", "Summer", "Fall", "Winter"]
)
season_mapping = {
    "Spring": 1,
    "Summer": 2,
    "Fall": 3,
    "Winter": 4
}

if selected_season != "All Seasons":
    season_value = season_mapping[selected_season]
    filtered_data = filtered_data[
        filtered_data['season'] == season_value
    ]
#############
selected_weather = st.sidebar.selectbox(
    'Select Weather',
    options=[
        "All Weather",
        "Clear",
        "Mist / Cloudy",
        "Light Rain / Snow",
        "Heavy Rain / Snow"
    ]
)
weather_mapping = {
    "Clear": 1,
    "Mist / Cloudy": 2,
    "Light Rain / Snow": 3,
    "Heavy Rain / Snow": 4
}
if selected_weather != 'All Weather':
    weather_value = weather_mapping[selected_weather]
    filtered_data = filtered_data[
        filtered_data['weathersit'] == weather_value
                ]
##### selected hours
selected_hours = st.sidebar.slider(
    "Select Hour Range",
    min_value=0,
    max_value=23,
    value=(0, 23)
)
start_hour , end_hour = selected_hours
filtered_data = filtered_data[(filtered_data['hr'] >= start_hour)&(filtered_data['hr']<=end_hour)]

#####################3
########### handle empty data ##########33
if filtered_data.empty:
    st.warning("No data available for the selected filters.")
    st.stop()


tab1, tab2, tab3 = st.tabs([
    "Overview",
    "Rental Analysis",
    "User Analysis"
])



# Overview Tab
with tab1:
    st.header('Dataset Overview')

    total_rentals = get_total_rental(filtered_data)
    average_rentals = get_average_rentals(filtered_data)
    peak_hour = get_peak_hour(filtered_data)
    registered_percentage = get_registered_percentage(filtered_data)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric('Total Rentals', f'{total_rentals:,}')
    col2.metric('Average Rentals', f'{average_rentals:.2f}')
    col3.metric('Peak Hour', f'{peak_hour}:00')
    col4.metric('Registered Users', f'{registered_percentage:.1f}%')

    st.subheader('Key Insights')

    insights = get_insights(filtered_data)

    for insight in insights:
        st.write(f"- {insight}")


# Rental Analysis Tab
with tab2:
    st.header('Rental Analysis')

    st.subheader('Yearly Rentals')
    st.write(
    "This chart compares the total number of bike rentals "
    "between 2011 and 2012."
)
    yearly_rentals = get_yearly_rentals(data)
    fig = plot_yearly_rentals(yearly_rentals)
    st.pyplot(fig)


    st.subheader('Hourly Rentals')
    st.write(
    "This chart shows the average number of bike rentals "
    "during each hour of the day."
)
    hourly_rentals = get_hourly_rentals(filtered_data)
    fig = plot_hourly_rentals(hourly_rentals)
    st.pyplot(fig)

    st.subheader('Temperature vs Bike Rentals')
    st.write(
    "This chart explores the relationship between "
    "temperature and bike rental demand."
    )
    fig = plot_temperature_vs_rentals(filtered_data)
    st.pyplot(fig)
    st.subheader('Bike Rentals by Day and Hour')

    st.write(
        "This heatmap shows the average bike rental demand "
        "for each hour across different days of the week."
    )

    fig = plot_weekday_hour_heatmap(filtered_data)
    st.pyplot(fig)

    st.subheader('Seasonal Rentals')
    st.write(
    "This chart compares the average bike rentals "
    "across different seasons."
)
    seasonal_rentals = get_seasonal_rentals(filtered_data)
    fig = plot_seasonal_rentals(seasonal_rentals)
    st.pyplot(fig)
    


# User Analysis Tab
with tab3:
    st.header('User Analysis')

    user_rentals = get_user_rentals(filtered_data)
    weather_rentals = get_weather_rentals(filtered_data)

    st.subheader('User Type & Weather Analysis')
    st.write(
    "This analysis compares casual and registered rentals "
    "and explores how weather conditions affect demand."
)
    fig = plot_user_and_weather(user_rentals, weather_rentals)
    st.pyplot(fig)

    st.subheader('User Type Contributions')
    st.write(
    "This chart shows the percentage contribution "
    "of casual and registered rentals."
)
    fig = pie_chart(user_rentals)
    st.pyplot(fig)
