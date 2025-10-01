
import pandas as pd
from sqlalchemy import create_engine
username = "root"
password = "root"
host = "localhost"
database = "nutrition_paradox"

# Create engine
engine = create_engine(f"mysql+mysqlconnector://{username}:{password}@{host}/{database}")


obesity_query1='''
SELECT Region, 
       AVG(Mean_Estimate) AS avg_obesity
FROM Obesity
WHERE Year =2022 and Region IS NOT NULL
GROUP BY Region
ORDER BY avg_obesity DESC
LIMIT 5;
'''

top5_regions_avg_obesity=pd.read_sql(obesity_query1,engine)


obesity_query2='''
select country,avg(mean_estimate) as avg_obesity
from obesity
group by country
order by avg_obesity desc
limit 5;
'''

top5_high_countries=pd.read_sql(obesity_query2,engine)

obesity_query3='''
select year,avg(mean_estimate) as avg_obesity
from obesity
where country='india'
group by year
order by year;
'''

india_trend=pd.read_sql(obesity_query3,engine)

obesity_query4='''
select gender,avg(mean_estimate) as avg_obesity
from obesity
group by gender
order by avg_obesity desc;
'''

obesity_genderwise=pd.read_sql(obesity_query4,engine)


obesity_query5='''
select obesity_level,age_group,count(distinct country) as country_count
from obesity
group by obesity_level,age_group
order by country_count desc;
'''
obesity_country_wise=pd.read_sql(obesity_query5,engine)


obesity_query6='''(
  SELECT 'Least Reliable' AS Category, Country, AVG(CI_Width) AS avg_ci
  FROM Obesity
  GROUP BY Country
  ORDER BY avg_ci DESC
  LIMIT 5
)
UNION ALL
(
  SELECT 'Most Consistent' AS Category, Country, AVG(CI_Width) AS avg_ci
  FROM Obesity
  GROUP BY Country
  ORDER BY avg_ci ASC
  LIMIT 5
);'''

reliable_consistent_countries=pd.read_sql(obesity_query6,engine)


obesity_query7='''
select age_group , avg(mean_estimate) as avg_obesity
from obesity
group by age_group
order by avg_obesity;
'''

obesity_agewise=pd.read_sql(obesity_query7,engine)


obesity_query8='''
select country,avg(mean_estimate) as avg_obesity,avg(ci_width) as avg_ci
from obesity
group by country
having avg(mean_estimate)<15 and avg(ci_width) <2
order by avg_obesity,avg_ci
limit 10;
'''
obesity_lowavg_lowci=pd.read_sql(obesity_query8,engine)


obesity_query9='''
with female_obesity as (
    select country,year,avg(mean_estimate) as avg_female
    from obesity
    where gender='SEX_FMLE'
    group by country,year
),
male_obesity as (
    select country,year,avg(mean_estimate) as avg_male
    from obesity
    where gender='SEX_MLE'
    group by country,year
)
select fo.country,fo.year,fo.avg_female,mo.avg_male,(fo.avg_female-mo.avg_male) as difference
from female_obesity as fo
join male_obesity as mo
on fo.country=mo.country
and fo.year=mo.year
where(fo.avg_female-mo.avg_male) > 5
order by difference desc
limit 20;
'''

female_obesity_morethan_male=pd.read_sql(obesity_query9,engine)


obesity_query10='''
select year,avg(mean_estimate) as global_avg
from obesity
where country='global'
group by year
order by year;
'''

global_trend=pd.read_sql(obesity_query10,engine)

#malnutrition queries

malnutrition_query1='''
select age_group ,avg(mean_estimate) as avg_malnutrition
from malnutrition
group by age_group
order by avg_malnutrition;
'''
malnutrition_agewise=pd.read_sql(malnutrition_query1,engine)

malnutrition_query2='''
select country,avg(mean_estimate) as avg_estimate
from malnutrition
where country not in ('Global','SEAR','AFR','AMR','EMR','EUR','WPR')
group by country
order by avg_estimate desc
limit 5;
'''
malnutrition_top5_countries=pd.read_sql(malnutrition_query2,engine)

malnutrition_query3='''
select region,`year`,avg(mean_estimate) as avg_estimate
from malnutrition
where region='africa'
group by `year`
order by year;
'''
malnutrition_african_trend=pd.read_sql(malnutrition_query3,engine)

malnutrition_query4='''
select gender,avg(mean_estimate) as gender_avg
from malnutrition
group by gender
order by gender_avg;
'''
malnutrition_genderwise=pd.read_sql(malnutrition_query4,engine)


malnutrition_query5='''
select age_group, avg(ci_width) as avg_ci,malnutrition_level
from malnutrition
group by age_group,malnutrition_level
order by avg_ci;
'''
malnutrition_level_by_avgci=pd.read_sql(malnutrition_query5,engine)


malnutrition_query6='''
select `year`,country,avg(mean_estimate) as avg_estimate
from malnutrition
where country in ('India','Nigeria','Brazil')
group by `year`,country
order by `year`;
'''
mal_yearlychangein_afr_ind_nig=pd.read_sql(malnutrition_query6,engine)


malnutrition_query7='''
select region,avg(mean_estimate) as avg_estimate
from malnutrition
where region is not null
group by region
order by avg_estimate;
'''

malnutrition_low_regions=pd.read_sql(malnutrition_query7,engine)

malnutrition_query8='''
SELECT country, minimum, maximum, difference
FROM (
    SELECT country,
           MIN(mean_estimate) AS minimum,
           MAX(mean_estimate) AS maximum,
           (MAX(mean_estimate) - MIN(mean_estimate)) AS difference
    FROM malnutrition
    GROUP BY country
    HAVING difference > 0
) t
ORDER BY difference DESC;

'''
malnutrition_increasing_countries=pd.read_sql(malnutrition_query8,engine)


malnutrition_query9='''
select `year`,min(mean_estimate)as minimum_level,max(mean_estimate) as maximum_level
from malnutrition
group by `year`
order by `year`;
'''
malnutrition_min_max=pd.read_sql(malnutrition_query9,engine)


malnutrition_query10='''
select country,`year`,avg(ci_width) as avg_ci_width
from malnutrition
where ci_width >5
group by country, `year`
order by `year`,country;
'''
malnutrition_high_ci=pd.read_sql(malnutrition_query10,engine)

#combined queries

combined_query1='''
with obesity_data as(
select country,avg(mean_estimate) as obesity_value
from obesity 
where country in ('India','China','Japan','Thailand','Switzerland')
group by country
),
malnutrition_data as (
select country,avg(mean_estimate) as malnutrition_value
from malnutrition 
where country in ('India','China','Japan','Thailand','Switzerland')
group by country
)
select o.country, o.obesity_value,m.malnutrition_value
from obesity_data as o
join malnutrition_data m on o.country=m.country
order by country;
'''
obesity_malnutrition_country=pd.read_sql(combined_query1,engine)

combined_query2='''
with obesity_gender as (
select gender,avg(mean_estimate) as avg_obesity
from obesity
group by gender
),
malnutrition_gender as (select gender, avg(mean_estimate) as avg_malnutrition
from malnutrition
group by gender
)
select o.gender,o.avg_obesity,m.avg_malnutrition,(o.avg_obesity - m.avg_malnutrition) AS disparity
from obesity_gender o
join malnutrition_gender m
on o.gender=m.gender
order by gender;
'''
combination_gender_disparity=pd.read_sql(combined_query2,engine)

combined_query3='''
with obesity_region as (
select region,avg(mean_estimate) as avg_obesity
from obesity
where region in ('Africa','Americas')
group by region
),
malnutrition_region as (select region, avg(mean_estimate) as avg_malnutrition
from malnutrition
where region in ('Africa','Americas')
group by region
)
select o.region,o.avg_obesity,m.avg_malnutrition,(o.avg_obesity - m.avg_malnutrition) AS disparity
from obesity_region o
join malnutrition_region m
on o.region=m.region
order by region;
'''
combination_regionwise=pd.read_sql(combined_query3,engine)

combined_query4='''
WITH obesity_data AS (
    SELECT country, AVG(mean_estimate) AS obesity_value
    FROM obesity
    GROUP BY country
),
malnutrition_data AS (
    SELECT country, AVG(mean_estimate) AS malnutrition_value
    FROM malnutrition
    GROUP BY country
)
SELECT 
    o.country,
    o.obesity_value,
    m.malnutrition_value
FROM obesity_data o
JOIN malnutrition_data m
    ON o.country = m.country
ORDER BY o.obesity_value ASC, m.malnutrition_value DESC;
'''
obesity_malnutrition_countrywise=pd.read_sql(combined_query4,engine)


combined_query5='''
with obesity_data as (
select age_group, avg(mean_estimate) as obesity_value
from obesity
group by age_group),
malnutrition_data as (
select age_group,avg(mean_estimate) as malnutrition_value
from malnutrition
group by age_group)

select o.age_group,o.obesity_value,m.malnutrition_value
from obesity_data o
join malnutrition_data m
on o.age_group=m.age_group;
'''
combined_agewise=pd.read_sql(combined_query5,engine)





