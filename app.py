import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import Queries
import matplotlib.pyplot as plt

engine = create_engine("mysql+mysqlconnector://root:root@localhost/nutrition_paradox")

@st.cache_data(ttl=600)  # Cache results for 10 minutes
def get_query_results(sql):
    return pd.read_sql(sql, engine)


st.set_page_config(page_title='Global Helath Dashboard',layout='wide')
st.title('Global Health Dashboard')

menu=st.sidebar.selectbox('Select Analysis',['Obesity','Malnutrition','Combined'])

if menu=='Obesity':
    st.markdown("<h2 style='color:#FF4B4B'>Obesity Analysis</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color:#00FF00; font-size:18px'>Key insights here...</p>", unsafe_allow_html=True)

    #query1
    df1=get_query_results(Queries.obesity_query1)
    st.markdown("<h2 style='color:#89368a'>Top 5 Regions with Highest Obesity (2022)</h2>", unsafe_allow_html=True)
    st.dataframe(df1)
    fig, ax = plt.subplots(figsize=(8,4))
    ax.bar(df1['Region'], df1['avg_obesity'], color='orange')  
    ax.set_xlabel("Region")
    ax.set_ylabel("Average Obesity (%)")
    ax.set_title("Top 5 Regions with Highest Obesity (2022)")
    plt.xticks(rotation=30)

    st.pyplot(fig)

    #query2
    df2=get_query_results(Queries.obesity_query2)
    st.markdown("<h2 style='color:#89368a'>Top 5 countries with Highest Obesity</h2>", unsafe_allow_html=True)
    st.dataframe(df2)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.bar(df2['country'],df2['avg_obesity'],color='blue')
    ax.set_xlabel('Country')
    ax.set_ylabel('Average Obesity')
    ax.set_title('Top 5 countries with Highest Obesity')
    plt.xticks(rotation=35)
    st.pyplot(fig)

    #query3
    df3=get_query_results(Queries.obesity_query3)
    st.markdown("<h2 style='color:#89368a'>India trend in Obesity over years</h2>", unsafe_allow_html=True)
    st.dataframe(df3)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(df3['year'],df3['avg_obesity'],marker='o',linestyle='-',color='r')
    ax.set_xlabel('Year')
    ax.set_ylabel('AverageObesity')
    ax.set_title('India trend in Obesity over years')
    plt.xticks(rotation=35)
    st.pyplot(fig)

    #query4
    df4=get_query_results(Queries.obesity_query4)
    st.markdown("<h2 style='color:#89368a'>Obesity Gender wise</h2>", unsafe_allow_html=True)
    st.dataframe(df4)
    fig,ax=plt.subplots(figsize=(8,3))
    label_map = {
    'SEX_MLE': 'Male',
    'SEX_FMLE': 'Female',
    'SEX_BTSX': 'Both'
    }
    df4['gender_clean'] = df4['gender'].map(label_map)
    ax.pie(df4['avg_obesity'],labels=df4['gender_clean'],autopct='%1.1f%%',startangle=90,colors=['#1f77b4','#ff69b4','#2ca02c'])
    ax.set_title('Obesity Gender wise')
    st.pyplot(fig)

    #query5
        
    df5 = get_query_results(Queries.obesity_query5)
    st.markdown("<h2 style='color:#89368a'>Country Count by Obesity Level and Age Group</h2>", unsafe_allow_html=True)
    st.dataframe(df5)

    pivot_df = df5.pivot(index='age_group', columns='obesity_level', values='country_count').fillna(0)
    fig, ax = plt.subplots(figsize=(10,6))
    pivot_df.plot(kind='bar', stacked=True, ax=ax)
    ax.set_xlabel('Age Group')
    ax.set_ylabel('Number of Countries')
    ax.set_title('Country Count by Obesity Level and Age Group')
    plt.xticks(rotation=45)
    ax.legend(title="Obesity Level")
    st.pyplot(fig)

    #query6
    df6=get_query_results(Queries.obesity_query6)
    st.markdown("<h2 style='color:#89368a'>Top 5 Least Reliable & Most Consistent Countries (CI_Width)</h2>", unsafe_allow_html=True)
    st.dataframe(df6)

    least_reliable=df6.sort_values('avg_ci',ascending=False).head(5)
    most_consistent=df6.sort_values('avg_ci',ascending=True).head(5)

    fig,axes=plt.subplots(1,2,figsize=(14,6))
    axes[0].barh(least_reliable["Country"], least_reliable["avg_ci"], color="red")
    axes[0].set_title("Least Reliable (Highest CI Width)")
    axes[0].set_xlabel("Avg CI Width")
    axes[0].invert_yaxis() 

    axes[1].barh(most_consistent["Country"], most_consistent["avg_ci"], color="green")
    axes[1].set_title("Most Consistent (Lowest CI Width)")
    axes[1].set_xlabel("Avg CI Width")
    axes[1].invert_yaxis()
    st.pyplot(fig)

    #query7
    df7=get_query_results(Queries.obesity_query7)
    st.markdown("<h2 style='color:#89368a'>Average obesity by age group</h2>", unsafe_allow_html=True)
    st.dataframe(df7)

    fig,ax=plt.subplots(figsize=(8,4))
    plt.bar(df7['age_group'],df7['avg_obesity'],color='skyblue')
    ax.set_xlabel('age_group')
    ax.set_ylabel('avg_obesity')
    ax.set_title('Average obesity by age group')
    # plt.xticks(rotation=35)
    st.pyplot(fig)

    #query8
    df8=get_query_results(Queries.obesity_query8)
    st.markdown("<h2 style='color:#89368a'>Consistent Low Obesity Countries (Top 10)</h2>", unsafe_allow_html=True)
    st.dataframe(df8)

    fig,ax=plt.subplots(figsize=(8,4))
    plt.scatter(df8['avg_obesity'],df8['avg_ci'],c='blue',s=100,alpha=0.7,edgecolors='black')
    for i, country in enumerate(df8["country"]):
        ax.text(df8["avg_obesity"].iloc[i]+0.1, df8["avg_ci"].iloc[i], country, fontsize=9)
    ax.set_xlabel("Average Obesity (%)")
    ax.set_ylabel("Average CI Width")
    ax.set_title("Consistent Low Obesity Countries (Top 10)")
    st.pyplot(fig)

    #query9
    df9=get_query_results(Queries.obesity_query9)
    st.markdown("<h2 style='color:#89368a'>Countries where female obesity exceeds male by large margin (same year)</h2>", unsafe_allow_html=True)
    st.dataframe(df9)
    fig,ax=plt.subplots(figsize=(8,4))
    plt.bar(df9['country'],df9['difference'],color='skyblue')
    ax.set_xlabel('Country')
    ax.set_ylabel('Difference')
    ax.set_title('Countries where female obesity exceeds male by large margin (same year)')
    plt.xticks(rotation=25)
    st.pyplot(fig)

    #query10
    df10=get_query_results(Queries.obesity_query10)
    st.markdown("<h2 style='color:#89368a'>Global average obesity percentage per year</h2>", unsafe_allow_html=True)
    st.dataframe(df10)
    fig,ax=plt.subplots(figsize=(8,4))
    plt.plot(df10['year'],df10['global_avg'],marker='d',linestyle='-',color='brown')
    ax.set_xlabel('Year')
    ax.set_ylabel('Average global obesity')
    ax.set_title('Global average obesity percentage per year')
    st.pyplot(fig)

elif menu=='Malnutrition':
    st.header('Malnutrition Analysis')

    #query1
    df1=get_query_results(Queries.malnutrition_query1)
    st.subheader('Average malnutrition by age group')
    st.dataframe(df1)

    fig,ax=plt.subplots(figsize=(8,4))
    ax.bar(df1['age_group'],df1['avg_malnutrition'],color='#780000')
    ax.set_xlabel('Age Group')
    ax.set_ylabel('Average Malnutrition')
    ax.set_title('Average malnutrition by age group')
    st.pyplot(fig)

    #query2
    df2=get_query_results(Queries.malnutrition_query2)
    st.subheader('Top 5 countries with highest malnutrition')
    st.dataframe(df2)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.barh(df2['country'],df2['avg_estimate'],color='#dda15e')
    ax.set_xlabel('Average Estimate')
    ax.set_ylabel('Country')
    ax.set_title('Top 5 countries with highest malnutrition')
    st.pyplot(fig)

    #query3
    df3=get_query_results(Queries.malnutrition_query3)
    st.subheader('Malnutrition trend in african regions over the years')
    st.dataframe(df3)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(df3['year'],df3['avg_estimate'],color='#0a9396',marker='s',linestyle='--')
    ax.set_xlabel('Year')
    ax.set_ylabel('Average estimate')
    ax.set_title('Malnutrition trend in african regions over the years')
    st.pyplot(fig)

    #query4
    df4=get_query_results(Queries.malnutrition_query4)
    st.subheader('Gender based average malnutrition')
    st.dataframe(df4)
    fig,ax=plt.subplots(figsize=(8,3))
    label_map = {
    'SEX_MLE': 'Male',
    'SEX_FMLE': 'Female',
    'SEX_BTSX': 'Both'
    }
    df4['gender_clean'] = df4['gender'].map(label_map)
    ax.pie(df4['gender_avg'],labels=df4['gender_clean'],autopct='%1.1f%%',startangle=90,colors=['#1f77b4','#a53860','#2ca02c'])
    ax.set_title('Gender based average malnutrition')
    st.pyplot(fig)

    #query5
    df5 = get_query_results(Queries.malnutrition_query5)
    st.subheader("Malnutrition Level-wise (Average CI Width by Age Group)")
    st.dataframe(df5)
    pivot_df = df5.pivot(index="age_group", columns="malnutrition_level", values="avg_ci")
    fig, ax = plt.subplots(figsize=(10, 6))
    pivot_df.plot(kind="bar", ax=ax)
    ax.set_ylabel("Average CI Width")
    ax.set_xlabel("Age Group")
    ax.set_title("Malnutrition Level-wise Avg CI Width by Age Group")
    ax.legend(title="Malnutrition Level")
    plt.xticks(rotation=30)
    st.pyplot(fig)

    #query6
    df6=get_query_results(Queries.malnutrition_query6)
    st.subheader('Yearly malnutrition change in India,Nigeria,Brazil')
    st.dataframe(df6)
    df6_pivot = df6.pivot(index="year", columns="country", values="avg_estimate")
    fig, ax = plt.subplots(figsize=(10, 6))
    df6_pivot.plot(ax=ax, marker='o')
    ax.set_xlabel("Year")
    ax.set_ylabel("Average Malnutrition")
    ax.set_title("Yearly Malnutrition Change (India, Nigeria, Brazil)")
    ax.legend(title="Country")
    plt.xticks(rotation=30)
    st.pyplot(fig)

    #query7
    df7=get_query_results(Queries.malnutrition_query7)
    st.subheader('Regions with lowest malnutrition average')
    st.dataframe(df7)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.bar(df7['region'],df7['avg_estimate'],color='#7b2cbf')
    ax.set_xlabel("Region")
    ax.set_ylabel("Average Malnutrition")
    ax.set_title("Regions with Lowest Malnutrition Averages")
    plt.xticks(rotation=30)
    st.pyplot(fig)

    #query8
    df8=get_query_results(Queries.malnutrition_query8)
    st.subheader('Countries with increasing malnutrition')
    st.dataframe(df8)
    df8_top = df8.nlargest(10, "difference")
    fig,ax=plt.subplots(figsize=(10,7))
    ax.bar(df8_top['country'],df8_top['difference'],color='salmon')
    plt.xticks(rotation=45)
    st.pyplot(fig)

    #query9
    df9=get_query_results(Queries.malnutrition_query9)
    st.subheader('Min/Max malnutrition levels year_wise comparison')
    st.dataframe(df9)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(df9['year'],df9['minimum_level'],marker='o',label='Minimum_level',color='#22577a')
    ax.plot(df9['year'],df9['maximum_level'],marker='d',label='Maximum_level',color='#ef476f')
    ax.set_xlabel('Year')
    ax.set_ylabel('difference')
    ax.set_title('Min/Max malnutrition levels year_wise comparison')
    ax.legend()
    st.pyplot(fig)

    #query10
    df10 = get_query_results(Queries.malnutrition_query10)

    st.subheader("High CI Width Flags for Monitoring (CI_width > 5)")
    st.dataframe(df10)
    fig, ax = plt.subplots(figsize=(12, 6))
    df10_pivot = df10.pivot(index="year", columns="country", values="avg_ci_width")
    df10_pivot.plot(kind="bar", ax=ax)
    ax.set_xlabel("Year")
    ax.set_ylabel("Average CI Width (>5)")
    ax.set_title("High CI Width Monitoring by Country and Year")
    plt.xticks(rotation=45)
    ax.legend(title="Country", bbox_to_anchor=(1.05, 1), loc="upper left")
    st.pyplot(fig)

elif menu=='Combined':
    st.header('Combined Analysis')

    #query1

    df1 = get_query_results(Queries.combined_query1)
    st.subheader("Obesity vs Malnutrition Comparison (5 Countries)")
    st.dataframe(df1)
    fig, ax = plt.subplots(figsize=(10, 6))
    df1.set_index("country")[["obesity_value", "malnutrition_value"]].plot(
        kind="bar", ax=ax
    )
    ax.set_ylabel("Average Estimate")
    ax.set_title("Obesity vs Malnutrition")
    ax.legend(title="Metric")
    st.pyplot(fig)

    #query2
    df2 = get_query_results(Queries.combined_query2)
    st.subheader("Gender-based Disparity in Obesity vs Malnutrition")
    st.dataframe(df2)
    fig, ax = plt.subplots(figsize=(8, 6))
    df2.set_index("gender")[["avg_obesity", "avg_malnutrition"]].plot(
        kind="bar", ax=ax
    )
    ax.set_ylabel("Average Estimate")
    ax.set_title("Gender-based Comparison")
    ax.legend(title="Metric")
    st.pyplot(fig)

    #query3
    df3 = get_query_results(Queries.combined_query3)
    st.subheader("Region-wise Avg Estimates (Africa & Americas)")
    st.dataframe(df3)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(df3["region"], df3["avg_obesity"], label="Obesity")
    ax.bar(df3["region"], df3["avg_malnutrition"], bottom=df3["avg_obesity"], label="Malnutrition")
    ax.set_ylabel("Average Estimate")
    ax.set_title("Obesity & Malnutrition by Region")
    ax.legend()
    st.pyplot(fig)

    #query4
    df4 = get_query_results(Queries.combined_query4)
    df4 = df4.head(20)
    st.subheader("Countries with Rising Obesity & Declining Malnutrition")
    st.dataframe(df4)
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df4["country"], df4["obesity_value"], label="Obesity ↑", color="red")
    ax.bar(df4["country"], df4["malnutrition_value"], label="Malnutrition ↓", color="green")
    ax.set_ylabel("Average Estimate")
    ax.set_title("Obesity ↑ vs Malnutrition ↓")
    ax.legend()
    plt.xticks(rotation=45)
    st.pyplot(fig)

    #query5
    df5 = get_query_results(Queries.combined_query5)
    st.subheader("Age-wise Trend: Obesity vs Malnutrition")
    st.dataframe(df5)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(df5["age_group"], df5["obesity_value"], marker="o", label="Obesity")
    ax.plot(df5["age_group"], df5["malnutrition_value"], marker="o", label="Malnutrition")
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Average Estimate")
    ax.set_title("Age-wise Obesity vs Malnutrition")
    ax.legend()
    st.pyplot(fig)
else:
    print('error in loading page')
