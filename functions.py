import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def set_chart_style():
    sns.set_theme(style="whitegrid", palette="Set2")
    plt.rcParams['figure.figsize'] = (10, 5)
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 11
def get_total_rental(data):
    return data['cnt'].sum()


def get_average_rentals(data):
    return data['cnt'].mean()

def get_peak_hour(data):
    hourly_rentals = data.groupby('hr')['cnt'].mean()
    return hourly_rentals.idxmax()

def get_registered_percentage(data):
    registered = data['registered'].sum()
    total = data['cnt'].sum()
    return (registered / total) *100
def get_yearly_rentals(data):
    yearly_rentals = data.groupby('yr')['cnt'].sum()
    yearly_rentals.index = yearly_rentals.index+2011
    return yearly_rentals
def plot_yearly_rentals(yearly_rentals):
    fig , ax = plt.subplots(figsize=(8,5))
    sns.barplot(
        x=yearly_rentals.index ,
        y=yearly_rentals.values,
        ax=ax,
        palette='viridis'

    )
    ax.set_title('Total Bike Rentals by Year')
    ax.set_xlabel('Year')
    ax.set_ylabel('Total Rentals')

    return fig
def get_hourly_rentals(data):
    hourly_rentals = data.groupby('hr')['cnt'].mean()
    return hourly_rentals
def plot_hourly_rentals(hourly_rentals):
    fig , ax = plt.subplots(figsize=(10,5))
    sns.lineplot(
        x=hourly_rentals.index ,
        y=hourly_rentals.values,
        marker='o',
        color ='g',
        ax=ax
    )
    ax.set_title('Average Bike Rentals by Hour')
    ax.set_xlabel('Hour of the Day')
    ax.set_ylabel('Average Rentals')
    ax.set_xticks(range(24))
    ax.grid()

    return fig

def get_seasonal_rentals(data):
    seasonal_rentals = data.groupby('season')['cnt'].mean()
    season_mapping = {
        1: 'Spring',
        2: 'Summer',
        3: 'Fall',
        4: 'Winter'
    }

    seasonal_rentals.index = seasonal_rentals.index.map(season_mapping)
    return seasonal_rentals
def plot_seasonal_rentals(seasonal_rentals):
    fig , ax = plt.subplots(figsize=(8,5))
    sns.barplot(
        x=seasonal_rentals.index,
        y=seasonal_rentals.values,
        ax=ax,
        palette='viridis'
    )
    ax.set_title('Average Bike Rentals by Season')
    ax.set_xlabel('Season')
    ax.set_ylabel('Average Rentals')

    return fig

#######################3 subplots@################333
def get_user_rentals(data):
    user_rentals = data[['casual', 'registered']].sum()
    return user_rentals


def get_weather_rentals(data):
    weather_rentals = data.groupby('weathersit')['cnt'].mean()

    weather_mapping = {
        1: 'Clear',
        2: 'Mist / Cloudy',
        3: 'Light Rain / Snow',
        4: 'Heavy Rain / Snow'
    }

    weather_rentals.index = weather_rentals.index.map(weather_mapping)

    return weather_rentals




def plot_user_and_weather(user_rentals, weather_rentals):

    fig, ax = plt.subplots(1, 2, figsize=(14, 5))

    sns.barplot(
        x=user_rentals.index,
        y=user_rentals.values,
        ax=ax[0]
    )

    ax[0].set_title('Casual vs Registered Rentals')
    ax[0].set_xlabel('User Type')
    ax[0].set_ylabel('Total Rentals')

    sns.barplot(
        x=weather_rentals.index,
        y=weather_rentals.values,
        ax=ax[1]
    )

    ax[1].set_title('Average Bike Rentals by Weather')
    ax[1].set_xlabel('Weather Condition')
    ax[1].set_ylabel('Average Rentals')
    ax[1].tick_params(axis='x', rotation=20)

    fig.tight_layout()

    return fig


def pie_chart(user_rentals):
    fig, ax = plt.subplots(figsize=(2, 2))

    ax.pie(
        x=user_rentals.values,
        labels=user_rentals.index,
        autopct='%1.1f%%',
        colors=["#F05AD4", "#E6DA60"]
    )

    ax.set_title('User Type Contributions to Bike Rentals')

    return fig

def get_insights(data):

    if data.empty:
        return ["No data available for the selected filters."]

    hourly_rentals = data.groupby('hr')['cnt'].mean()

    peak_hour = hourly_rentals.idxmax()

    average_rentals = data['cnt'].mean()

    total_rentals = data['cnt'].sum()

    insights = [
        f"Total rentals for the selected filters: {total_rentals:,.0f}",
        f"Average rentals per hour: {average_rentals:.2f}",
        f"The busiest hour is {peak_hour}:00"
    ]

    return insights



def plot_temperature_vs_rentals(df):
    fig, ax = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=df,
        x='temp',
        y='cnt',
        alpha=0.3,
        s=20,
        ax=ax
    )

    ax.set_title('Temperature vs Bike Rentals')
    ax.set_xlabel('Normalized Temperature')
    ax.set_ylabel('Total Bike Rentals')

    return fig


def plot_weekday_hour_heatmap(df):
    heatmap_data = df.pivot_table(
        index='weekday',
        columns='hr',
        values='cnt',
        aggfunc='mean'
    )

    weekday_mapping = {
        0: 'Sunday',
        1: 'Monday',
        2: 'Tuesday',
        3: 'Wednesday',
        4: 'Thursday',
        5: 'Friday',
        6: 'Saturday'
    }

    heatmap_data = heatmap_data.reindex(range(7))
    heatmap_data.index = heatmap_data.index.map(weekday_mapping)

    fig, ax = plt.subplots(figsize=(14, 6))

    sns.heatmap(
        heatmap_data,
        cmap='YlOrRd',
        annot=False,
        linewidths=0.5,
        ax=ax
    )

    ax.set_title('Average Bike Rentals by Day and Hour')
    ax.set_xlabel('Hour of the Day')
    ax.set_ylabel('Day of the Week')

    return fig

