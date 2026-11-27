# Bike Sharing Dashboard

## Project Overview
An interactive dashboard built using Python and Streamlit to analyze bike sharing rental patterns and understand the factors affecting bike rental demand.

## Live Dashboard
[View Bike Sharing Dashboard](https://bike-sharing-dashboard-79eh53rwkmkvtzrm4njacr.streamlit.app/)

## Analysis Questions
This project explores the following questions:

1. What are the peak rental hours during working days and holidays?
2. How do weather conditions affect bike rentals?
3. How does temperature affect bike rental demand?
4. What is the difference between Casual and Registered users?
5. How did bike rentals change between 2011 and 2012?
6. Which season has the highest average bike rentals?
7. What is the busiest hour of the day?

## Features
- Interactive filters for year, season, weather, and hour.
- Key Performance Indicators (KPIs):
  - Total Rentals
  - Average Rentals
  - Peak Hour
  - Registered Users Percentage
- Yearly and hourly rental analysis.
- Seasonal and weather analysis.
- Casual vs Registered users analysis.
- Temperature vs rentals visualization.
- Day and hour heatmap.
- Dynamic insights based on selected filters.

## Technologies
- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit

## Project Structure
```text
Bike-Sharing-Dashboard/
├── app.py
├── functions.py
├── hour.csv
├── requirements.txt
└── README.md
```

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/emanmahmoud25/Bike-Sharing-Dashboard.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Bike-Sharing-Dashboard
   ```

3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## Conclusion

The Bike Sharing analysis provides insights into rental patterns and user behavior. By exploring different factors such as time, season, weather, and temperature, the dashboard helps understand how bike rental demand changes under different conditions.

The analysis also highlights the differences between Casual and Registered users and compares rental trends across different years.

Overall, this project demonstrates how data analysis and visualization can turn raw data into meaningful insights and support better decision-making for bike-sharing services.
