"""
Helper functions for Olympics Data Analyzer.
Contains all data processing and analysis utilities.
"""

import pandas as pd
import numpy as np


def medal_tally(df):
    """Calculate overall medal tally by region."""
    medal_df = df.drop_duplicates(subset=['Team', 'NOC', 'City', 'Sport', 'Event', 'Medal', 'Games'])
    medal_df = medal_df.groupby('region').sum(numeric_only=True)[['Gold', 'Silver', 'Bronze']].sort_values(
        'Gold', ascending=False
    ).reset_index()
    medal_df['Total'] = medal_df['Gold'] + medal_df['Silver'] + medal_df['Bronze']
    medal_df['Gold'] = medal_df['Gold'].astype('int')
    medal_df['Silver'] = medal_df['Silver'].astype('int')
    medal_df['Bronze'] = medal_df['Bronze'].astype('int')
    medal_df['Total'] = medal_df['Total'].astype('int')
    return medal_df


def country_year_list(df):
    """Get sorted lists of years and countries for filters."""
    years = df['Year'].unique().tolist()
    years.sort()
    years.insert(0, 'Overall')
    countries = np.unique(df['region'].dropna().values).tolist()
    countries.sort()
    countries.insert(0, 'Overall')
    return years, countries


def fetch_details(year, country, df):
    """Fetch medal details filtered by year and/or country."""
    medal_df = df.drop_duplicates(subset=['Team', 'NOC', 'City', 'Sport', 'Event', 'Medal', 'Games'])
    flag = 0
    if year == "Overall" and country == "Overall":
        temp = df
    if year != "Overall" and country == "Overall":
        temp = medal_df[medal_df['Year'] == int(year)]
    if year == "Overall" and country != "Overall":
        flag = 1
        temp = medal_df[medal_df['region'] == country]
    if year != "Overall" and country != "Overall":
        temp = medal_df[(medal_df['Year'] == int(year)) & (medal_df['region'] == country)]

    if flag == 1:
        x = temp.groupby('Year').sum(numeric_only=True)[['Gold', 'Silver', 'Bronze']].sort_values(
            'Year'
        ).reset_index()
    else:
        x = temp.groupby('region').sum(numeric_only=True)[['Gold', 'Silver', 'Bronze']].sort_values(
            'Gold'
        ).reset_index()

    x['Total'] = x['Gold'] + x['Silver'] + x['Bronze']
    x['Gold'] = x['Gold'].astype('int')
    x['Silver'] = x['Silver'].astype('int')
    x['Bronze'] = x['Bronze'].astype('int')
    x['Total'] = x['Total'].astype('int')
    return x


def data_over_time(df, col):
    """
    Calculate the count of unique values in 'col' per Year (Edition).
    Compatible with pandas 2.x.
    """
    over_time = df.drop_duplicates(['Year', col]).groupby('Year')[col].count().reset_index()
    over_time.columns = ['Editions', col]
    return over_time


def most_successfull(df, selected_sport):
    """Find the most successful athletes by medal count, optionally filtered by sport."""
    temp = df.dropna(subset=['Medal'])
    if selected_sport != 'Overall':
        temp = temp[temp['Sport'] == selected_sport]

    # Count medals per athlete
    medal_counts = temp['Name'].value_counts().reset_index()
    medal_counts.columns = ['Name', 'Medals']

    # Merge to get region and sport info
    x = medal_counts.head(15).merge(
        df[['Name', 'region', 'Sport']].drop_duplicates('Name'),
        on='Name',
        how='left'
    )
    return x


def most_successfull_athlete_country_wise(df, country):
    """Find the most successful athletes for a specific country."""
    temp = df.dropna(subset=['Medal'])
    temp = temp[temp['region'] == country]

    # Count medals per athlete
    medal_counts = temp['Name'].value_counts().reset_index()
    medal_counts.columns = ['Name', 'Medals']

    # Merge to get region and sport info
    x = medal_counts.head(15).merge(
        df[['Name', 'region', 'Sport']].drop_duplicates('Name'),
        on='Name',
        how='left'
    )
    return x


def yearwise_medal_tally(df, country):
    """Get year-wise medal tally for a specific country."""
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=['Team', 'NOC', 'City', 'Sport', 'Event', 'Medal', 'Games'])
    new_df = temp_df[temp_df['region'] == country]
    final_df = new_df.groupby('Year').count()['Medal'].reset_index()
    return final_df


def Country_event_heatmap(df, country):
    """Generate a heatmap pivot table of sports vs years for a country."""
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=['Team', 'NOC', 'City', 'Sport', 'Event', 'Medal', 'Games'])
    new_df = temp_df[temp_df['region'] == country].fillna(0)
    final_df = new_df.pivot_table(index='Sport', columns='Year', values='Medal', aggfunc='count').fillna(0)
    return final_df


def weight_v_height(df, sport):
    """Get weight vs height data, optionally filtered by sport."""
    athlete = df.drop_duplicates(['region', 'Name'])
    athlete = athlete.copy()
    athlete['Medal'] = athlete['Medal'].fillna('No Medal')
    if sport != 'Overall':
        temp = athlete[athlete['Sport'] == sport]
        return temp
    else:
        return athlete


def men_v_women(df):
    """Calculate men vs women participation over the years."""
    athlete = df.drop_duplicates(['region', 'Name'])
    men = athlete[athlete['Sex'] == 'M'].groupby('Year').count()['Name'].reset_index()
    women = athlete[athlete['Sex'] == 'F'].groupby('Year').count()['Name'].reset_index()
    final = men.merge(women, on='Year', how='left')
    final.rename(columns={'Name_x': 'Male', 'Name_y': 'Female'}, inplace=True)
    final = final.fillna(0)
    return final