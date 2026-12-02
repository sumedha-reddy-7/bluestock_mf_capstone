**Mutual Funds Project Summary**

**1. Executive Summary**

Investing in mutual funds has become popular. To understand the various types of mutual funds and behaviour surrounding investment decisions, substantial data needs to be analysed. I undertook this project to analyse mutual fund data and identify key insights.

I analysed multiple data sets which included information regarding mutual fund net asset values (NAV), investors’ trades and fund and benchmark index data. Firstly, I analysed and organised this data using Python and stored my processed data within an SQLite database.

I analysed the data to then identify investment behaviour and recognise investment trends. Age, gender and location (city tier) were also analysed to investigate variations in trading behaviour. Moreover, I analysed mutual fund performance using common metrics including CAGR, Sharpe Ratio, Sortino Ratio, Alpha and Beta.

Further, additional analysis techniques were implemented. Risk was analysed using VaR and CVaR. Investors’ behaviour was analysed using cohort analysis and a basic recommendation model was produced to identify and order mutual funds based on required performance and risk related criteria.

Finally, I created a 4 page Power BI dashboard to effectively and clearly present my conclusions.

Throughout this project I analysed data. I analysed both performance and risk and presented my conclusions visually.


**2. Problem Statement and Objectives**

2.1 Problem Statement

There are several data sets which can be used to analyse mutual funds, for example, NAVs, mutual fund information, investor data and benchmark data. It can be hard to understand these data sets individually and furthermore to assess both mutual fund and investor activity.
Within this project, data analysis and visualisations are employed to integrate the aforementioned data. This will enable the data to be analysed and understood more easily.

2.2 Objectives

The aims of this project are to:

1. Structure mutual fund, NAV, investor and benchmark data.
2. Process mutual fund data for analysis.
3. Create and effectively maintain a database for mutual fund data using SQLite.
4. Undertake Exploratory Data Analysis in order to identify trends in both investment and investor activity.
5. Assess mutual fund performance utilising various metrics including CAGR, Sharpe Ratio, Sortino Ratio, Alpha and Beta.
6. Analyse investment risk and calculate both VaR and Cvar.
7. Investigate investor data through cohort analysis and design a mutual fund recommendation system.
8. Construct a Power BI dashboard that effectively illustrates analysis results and resulting key insights.


**3. Data Sources**

Data was sourced relating to mutual funds, investors and the market. This was analysed to understand the sources of funds’ returns, as well as investors’ behaviour and the level of risk of mutual funds.

3.1 Fund Master

This dataset provides information on mutual funds including a fund’s AMFI code, fund house, name, category, sub-category and plan. Additional information provided includes the fund’s benchmark and expense ratio along with its risk classification.

Fund master data was primarily used to understand which funds exist and to merge fund information with that obtained from the performance analysis. It was also utilised within the construction of the mutual fund recommender model.


3.2 NAV Dataset

This dataset stores the net Asset Value (NAV) for each mutual fund plan, along with the relevant AMFI code and dates.

The NAV is the value of one unit of a mutual fund. Historic NAV data was analysed to determine a fund’s historical returns. It was also analysed to assess the performance and level of risk of funds.
There are 46,000 rows of data within the cleaned version of this dataset.


3.3 Investor Transactions

Investor transactions data provides information about an investor’s investment and withdrawal behaviour. Within this dataset there is data regarding an investor’s investor ID, date of transaction, AMFI code, type of transaction, value of the transaction and also an investor’s city, state, age, gender, income and payment method. Further information provided relates to whether an investor has completed KYC.

Investor transaction data was analysed to understand investor behaviour. It was also analysed to allow comparison between different investor categories and to assess trends in transaction volumes.
Within the cleaned data there are 32,778 rows of data for 5,000 investors.


3.4 Benchmark Indices

This dataset provides closing values for various market indices for example: NIFTY50, NIFTY100, NIFTY500, NIFTY Midcap 150, BSE Smallcap, CRISIL Liquid and CRISIL Gilt.

Benchmark returns were derived from this data. Fund returns were then compared against these benchmark returns to analyse how funds have performed in relation to the market. For initial Alpha and Beta analysis NIFTY50 was used as the benchmark index.


3.5 Data Processing

Data was stored within the projects ‘data/folder’. Following processing and validation, relevant datasets were stored within ‘data/processed’ for further analysis.

A SQLite database was created to store investor transaction and NAV data so that it could be analysed where required.



**4. System Architecture**

4.1 Overview

A process has been created for data collection, cleansing, analysis and display.
My project was divided into sections so that these could then be individually created and tested.

4.2 Processes

Processes include:

1. Data collection
Data on mutual funds, NAVs and investors and indices already exists and can be found in data/folder.

2. Data Cleansing
Python and Pandas are used to investigate and cleanse datasets. Data can then be imputed, selected and changed to suitable data formats for analysis.

3. Database
Clean data on NAVs and investors is then stored in a SQLite database. This makes it easier to retrieve and manipulate data using SQL.

4. Analysis
Analysis is undertaken through the use of Jupyter Notebooks. This includes initial and performance analysis. Additional analysis features risk, investor and recommendation analysis.

5. Dashboard
Following analysis, this is entered into Power BI. Cross-referencing of datasets takes place. Graphs, tables, and KPIs are then used to showcase analysed data.

6. Reporting
An analysis report and accompanying presentation are then produced. Furthermore the project’s GitHub site is maintained so that code and development can be recorded.


4.3 Software and systems

A range of software and systems was used to create my project for example,

Python – for analysis.
Pandas – for investigation and data manipulation.
NumPy – for analysis as well as financial analysis.
Matplotlib – for graph and visual creation to support analysis.
Jupyter Notebook – for initial, performance and further analysis.
SQLite – to store manipulated NAV and investor data.
SQL – to retrieve and analyse database data.
Power BI – to create a dashboard and display analysis.
Github – for version control, development recording and as a code archive.
Visual Studio Code – as a development tool for file editing and manipulation.


4.4 Overview

To summarise, the processes used were;
Raw Datasets → Data Cleansing → Database (SQLite) → Analysis → Power BI Dashboard → Report and Presentation

Each part of this process converts data sets to provide insightful information regarding mutual fund performance, investor activity and risk.



**5. ETL design**

ETL is the process of extracting data, transforming it and subsequently loading it in an appropriate location for analysis.
Python and Pandas were used here to extract, transform and load data. Cleaned data was then loaded into Sqlite.


5.1 Extract

Datasets were extracted from given CSVs. These covered areas such as mutual funds, their NAVs, investor transactions and benchmark indices.
Files were then loaded into Python. Scripts enabled the CSVs to be imported into Pandas DataFrames so that the data could be manipulated.


5.2 Transform

Following data extraction I transformed the data so that it was analysable.
This involved:
Converting date variables into a date time format.

Converting variables containing NAV and transaction values into a numerical format.

Deleting data where key variables are either missing or incorrect.

Removing duplicate data.

Investigating NAV data and discarding negative values.

Ordering data by fund code and date.

Selecting and re-ordering variables so that they were most appropriate for analysis.

With regards to NAV data, gaps in the calendar were not imputed. Available data was retained so that daily returns would not be calculated.

Post-cleaning, there were 46,000 and 32,778 rows within the NAV and investor transactions datasets respectively.


5.3 Load

Having cleaned the data, the fund NAV and investor transaction data was then loaded into an SQLite database labelled `mutual_fund.db’.

Two principle tables were developed:

nav_history – This contains the AMFI code, date and NAV for each data point.

Investor_transactions – This holds investors’ IDs, dates of transactions, relevant fund codes, type of transaction and monetary value along with further investor data.

SQL was then utilised to interrogate the database. Analysis was undertaken on aspects such as investors’ transaction behaviour, money invested and investor categorisation.


5.4 ETL results

The ETL process transformed the original data sets and enabled them to be analysed.

Dividing the data extraction, transformation and loading processes allowed the project to be more easily handled. Furthermore, the cleansed data was able to be used again within analysis Jupyter Notebooks and the dashboard.



**6. Exploratory Data Analysis**

Exploratory Data Analysis was conducted on my cleaned datasets to determine key information about them. Python, Pandas and Matplotlib were used.
This involved investigating investors’ transactions, types of investment, age and gender and also NAV.

6.1 General information

There were 32,778 investor transaction records within the cleaned transaction set. Correspondingly, there were 46,000 records in the cleaned NAV set.

Initial investigations were then undertaken to establish the make-up of the datasets. In addition, the data types of each variable were also assessed. Summary statistics were produced and gaps and redundancies within the data were investigated.

6.2 Transaction data

Summary statistics and a box plot were produced to investigate the spread of transaction values.

On average, investors made transactions valued at around ₹1,07,437. However, the median value was only ₹17,782.50. Therefore, there is a significant spread in transaction values between investors.
The inter-quartile range was used to analyse the data which highlighted 977 high value transactions. This constitutes 2.98% of the total transaction set. These transactions were not removed as high transaction values can be indicative of genuine investment behaviour.

6.3 Transaction type

Investors can make one of three types of transactions;

SIP – 19,716 transactions;

Lumpsum – 8,095 transactions; and

Redemption – 4,967 transactions.

Investors predominantly undertake SIPs and so regular investment is a key area of investor behaviour.

6.4 Age and Gender

Investors’ age and gender were investigated to assess how these factors relate to transaction behaviour.

Age
Investors aged 26-35 had the most transactions, with 13,463 in total. Next was the 36-45 age group, who had 8,146 transactions.

Gender
Investors had 21,809 transactions and females had 10,969.


This therefore enabled me to recognise the differing transaction behaviours of various investor subgroups.

6.5 City Tiers

Transactions were also analysed for investors based in Tier 1 cities and those in Tier 2 cities. Within the dataset, these are denoted as T30 and B30 respectively.

T30 cities had 21,719 transactions.
B30 cities had 11,059 transactions.

Clearly, more transactions were undertaken by investors in T30 cities compared to B30 cities.

6.6 NAV data

Investors can also invest in different mutual funds and so I analysed the NAVs of these schemes.

A line graph was plotted to illustrate how the NAV of a particular scheme has evolved throughout the investigation period. This was therefore valuable in enabling me to recognise how the value of a fund has altered and thus allowed further calculations to then be made to analyse fund performance and risk.

6.7 Main findings

As a result of the Exploratory Data Analysis, I recognised that:

SIPs resulted in the greatest number of transactions.

Investors aged 26-35 had the most transactions.

Investors in T30 cities had more transactions than those in B30 cities.

Transaction values were highly variable and included just a limited number of large transactions.

There were transactions undertaken by 5,000 investors.

NAV values fluctuated. Further work is required to analyse how well funds are performing.

Overall, the Exploratory Data Analysis was beneficial in enabling me to recognise the composition of the data sets. It then acted as a foundation for subsequent performance and risk analyses.



**7. Fund Performance Analysis**

Having analysed data I then looked at each of the schemes and analysed their performance. This enabled me to analyse how effectively funds have performed and to evaluate the link between their performance and risk.

Python, Pandas and NumPy were used to calculate performance data and this was then collated onto a fund performance scorecard.

7.1 Compound Annual Growth Rate (CAGR)

This displays the yearly growth rate of an investment for a specified period.

To work out the compound annual growth rate of a fund I used the final Net Asset Value (NAV) and the difference in days between the two dates.
This thus enabled me to assess how effectively funds had grown over the chosen time period and so facilitate the comparison of different funds’ performances.

7.2 Annualised Volatility

Volatility is a measurement of the extent to which a fund’s performance varies. Funds can be highly volatile (i.e. display extreme fluctuations) or show more consistent behaviour (low volatility).

I analysed the standard deviation of daily performances for each fund and then multiplied this by the square root of 252 (the number of trading days in a year), to annualise the volatility.

This then enabled me to analyse and compare the historical risk levels of different funds.

7.3 Sharpe Ratio

The Sharpe Ratio is used to analyse the return that is gained per unit of risk. It is the ratio of the difference between a fund’s performance and the risk free rate and the fund’s volatility.

The greater the Sharpe Ratio, the more effectively a fund is gaining returns relative to the risk it is undertaking.

For this project I took the risk free rate to be 6%.

7.4 Sortino Ratio

Like the Sharpe Ratio, the Sortino Ratio analyses the return that is gained relative to a fund’s risk. However, in contrast to the Sharpe Ratio it solely evaluates a fund’s adverse volatility.

Whilst analysing a fund’s volatility, only those periods where performance falls short of a specified level are adversely affected. For this project this level was defined as 0%.

A high Sortino Ratio suggests that a fund has performed effectively in adverse performance situations. Therefore it is a particularly relevant analysis tool for risk averse investors.

7.5 Alpha and Beta

These were analysed to understand how a fund’s performance is affected by the market.

- Alpha provides an indication of whether or not a fund has out or under performed the market having accounted for its market related risk. If Alpha is positive then the fund has out performed expectations.

- Beta demonstrates the effect that fluctuations in a market index have on a fund’s performance. Where beta exceeds 1, a fund is more volatile than the market. Conversely, if it is less than 1 then it is less volatile.

The NIFTY50 index was utilised as the reference point for both Alpha and Beta analysis. This was done to ensure consistency in my analysis for all funds.

7.6 Fund Performance Scorecard

Having analysed performance data, I collated this information onto a scorecard.

This scorecard summarises details relating to the annualised return, volatility, Sharpe Ratio, Sortino Ratio, Alpha and Beta of all 40 funds.

It therefore facilitated the effective comparison of funds and enabled me to recognise which funds had particular historical performance and risk characteristics.

7.7 Analysis Highlights

Analysis of fund performance produced the following key results:

- On average, funds achieved an annualised return of 16.72%.

- The top Sharpe Ratio attained by a fund was 1.51.

- An annualised return of around 32.80% was achieved.

- The best Sortino Ratio achieved was 4.72.

- Furthermore, the dashboard provided comparative information regarding funds’ performances, volatilities, Alphas and Betas.

As a whole, this analysis enabled me to analyse mutual fund performance. Not only was performance assessed, but also the associated risk. This therefore enabled me to recognise funds that provided good returns whilst also maintaining acceptable levels of risk.



**8. Advanced Analytics**

Further analysis has been undertaken in order to analyse funds, and investor and recommendation behaviour.

8.1 Value at Risk (VaR) and Conditional Value at Risk (CVaR)

In order to analyse the potential negative returns of a mutual fund, I analysed its Value at Risk and Conditional Value at Risk. Both were analysed at a 95% confidence level.

- Value at Risk (at 95%) identifies what level of return is such that 5% of past fund returns are at or below this.

- Conditional Value at Risk (at 95%) analyses the mean return of those values that are at or below the identified Value at Risk. This provides an indication of how bad the poorest performing timeframes were.

Historical data of past daily fund returns was analysed to derive these figures. This assists with analysing the negative return profiles of various funds.

Whilst these two figures are derived from past data they cannot be used as a definitive or predictive indicator of the maximum potential future negative return.


8.2 Investor Cohort Analysis

Analysis was undertaken to assess how investors behave over time.

A cohort was formed for each month representing when an investor’s initial transaction took place. Transactions were then analysed for these cohorts in subsequent months.

Analysis focused on 5,000 distinct investors and was split into 17 cohorts representing each month between January 2024 and May 2025.

It was noted that 34.24% of investors within the January 2024 cohort made a further transaction the subsequent month.

This analysis enables assessment to be made of whether investors continue to engage with mutual funds beyond their initial transaction. Again it should be recognised that although this analysis focuses on investors’ transactions month-by-month, this does not necessarily equate to continual engagement. Investors may miss a month and then re-engage at a later point in time.

8.3 Fund Recommendation Model

A rudimentary model was designed to analyse and subsequently prioritise mutual funds. This aimed to highlight funds that had generally performed favourably in relation to particular aspects of both their performance and charges.

The following were analysed:

Sharpe Ratio (35% weighting)

Annualised Return (30% weighting)

Reduced Volatility (25% weighting)

Reduced Expense Ratio (10% weighting)

An overall score was assigned to each fund. Rankings were then produced and the most favoured funds within the moderate risk category were identified.

Mirae Asset Large Cap Fund, SBI Bluechip Fund, Nippon India Large Cap Fund and ICICI Pru Bluechip Fund were amongst the most favoured funds.

This model facilitates a fundamental analysis of funds, again utilising historic information. However, it is not a personalised prioritisation tool as it fails to take account of an individual’s objectives, timescale and risk tolerance.



**9. Power BI Dashboard**
I developed a Power BI dashboard which allows for easy visualisation of the findings from the Mutual Fund analysis. There are four sections within the Power BI dashboard which highlight various elements of my project.

9.1 Executive Overview

This section summarises the investors’ activity.

It displays:
Approximate total investment value – ₹4 Billion
Total number of transactions – 32.78K
Average investment value per transaction – approx. ₹107.44K
Transaction data by month
Transactions split according to type
Investor data by age, gender and city classification.
There is also a slicer to analyse particular types of transaction.

9.2 Fund Performance

This section analyses and contrasts the performance of the mutual funds.

It shows:
Average annualised return
Mutual fund with the greatest Sharpe Ratio
Mutual fund with the greatest annualised return
Mutual fund with the greatest Sortino Ratio
Top 10 mutual funds in relation to their annualised return
Top 10 mutual funds in relation to their Sharpe Ratio
Performance indicators for each mutual fund
An AMFI code slicer can be used to analyse a chosen mutual fund.

9.3 Risk and Returns

This section is used to analyse and compare the risk and returns of various mutual funds.

It displays:
A graph which plots annualised volatility against annualised return
Top 10 mutual funds relating to volatility
Top 10 mutual funds relating to alpha
Top 10 mutual funds relating to beta
Average annualised volatility
Average beta
Such graphs assist in analysing the contrasting risk and return profiles of the mutual funds.

9.4 Investor Insights

This section enables me to analyse investors and their investing behaviour.

It shows:
Investment by age
Investment by gender
Transactions by method of payment
Investment by city classification (T30 or B30)
KYC validation.

This section therefore enables me to analyse the varying investor profiles and behaviour within my dataset.

Dashboard Screenshots
Below are screenshots of each section of my Power BI dashboard which demonstrate the completed product of my project.

**1. Executive Overview**

![Executive Overview](screenshots/executive_overview.png)

**2. Fund Performance**

![Fund Performance](screenshots/fund_performance.png)

**3. Risk and Returns Analysis**

![Risk and Returns Analysis](screenshots/risk_returns.png)

**4. Investor Insights**

![Investor Insights](screenshots/investor_insights.png)



**10. Key Insights**

Analysis of both investors and funds’ data provided key insights.

10.1 Investor Insights

There were 32,778 investor transactions by 5000 distinct investors.
Of these, SIPs were the most frequently executed.

Lumpsum investing and withdrawals involved 8,095 and 4,967 investor transactions respectively.

Those aged 26-35 executed the most investor transactions.

Transactions were also higher in T30 cities when compared to B30 cities.

On average, each investor transaction was worth around ₹107,437.

10.2 Fund Performance Insights

An average annualised return of 16.72% was achieved across the analysed funds.

The greatest Sharpe Ratio was 1.51.

The best annualised return was 32.80%.

Furthermore, the greatest Sortino Ratio was 4.72.

Analysis of fund performance therefore illustrated that funds can have distinct risk and 
return profiles.

10.3 Risk and Analytical Insights

Both VaR and CVaR were used to analyse a fund’s past negative risk exposure.

Analysis of cohorts highlighted that 34.24% of January 2024 cohort investors executed at least one transaction in February 2024.

The recommendation tool classifies funds according to their return, Sharpe Ratio, volatility and expense ratio.

Using a medium risk recommendation methodology produced a list of five recommended funds.

In summary, this project has demonstrated that investor transaction, fund NAV and fund data can be analysed together to further understand both fund and investor related issues.



**11. Limitations**

Whilst this project involves data analysis, performance analysis, risk analysis and dashboard creation, there are some areas for improvement.


11.1 Data

Analysis is affected by the data that can be analysed. Extended periods of NAV and transactions would enable greater insight into long term patterns.

As not all of the NAV data was recorded, percentage changes in NAV were analysed between points of recorded NAV. These may not perfectly equate to daily percentage changes.

Furthermore, the transaction data provides information for the sample of investors available. It may therefore not fully encapsulate the behaviour of all mutual fund investors.


11.2 Performance Analysis

A 6% figure was used for the risk free rate in the Sharpe Ratio analysis. Although this is indicative it may not always be suitable.

In the alpha and beta analysis NIFTY50 was adopted as a general performance benchmark. Specific mutual fund types may benefit from alternative benchmarks so that more precise inter-fund performance analysis can be undertaken.

Past performance and risk data does not ensure future outcomes.


11.3 Advanced Analytics

Whereas transaction analysis reflects investors’ monthly behaviour, it does not indicate ongoing investor retention.

The recommendations scoring system is basic and fails to take into account an investor’s specific objectives, time frame and risk tolerance.

VaR and CVaR are determined by reference to historical performance data. Consequently, they may fail to recognise all potential extreme market events.


11.4 Dashboard

The Power BI dashboard is generated from the analysed data. Unlike live dashboards, it is not constantly updated.

Dashboard outputs are reliant on both the quality and extent of source data.

Whilst these limitations do not detract from the value of this project, they identify further areas for enhancement.



**12. Recommendations and future development**

Development can continue and be improved by further analysing and displaying data.
Recommendations for improvement are as follows:

12.1 Improved Analysis

- Instead of analysing against the NIFTY50 index, analyse against sector indices.
- Extend the time period for which NAVs are analysed so as to evaluate a fund’s performance in differing markets.
- Analyse funds in 1, 3 and 5 year periods.

12.2 Improved Risk Analysis

- Introduce additional measures to analyse both market and large risk events.
- Analyse funds by reference to their risk and sector.
- Regularly re-analyse a fund’s risks using up-to-date NAVs.

12.3 Improved Recommendation Engine

- Further develop the recommendation engine by analysing an investor’s risk tolerance along with their investment goals and period.
- Include additional analysis such as sector and fund consistency and charges.
- Recommend funds for a range of risk tolerances.

12.4 Improved Investors’ Analysis

- Further and more widely collect investor data to aid analysis.
- Examine investor retention in the long-term.
- Evaluate how an investor’s age, earnings and location influence their investment choices.

12.5 Dashboard and Automation

- Automate data collection, and its analysis.
- Connect the dashboard to updated data sources in order to easily re-create reports.
- Introduce additional interactive dashboards and filters to further facilitate data analysis.

Continuing development in these areas will allow the project to further improve as a mutual fund analytical tool. Furthermore, there is potential to gain further knowledge regarding fund performance and risks together with investor behaviour.



**13. Conclusion**

Data relating to both mutual funds and investors was analysed. Data was subsequently processed and added to an SQLite database which enabled me to analyse it.

Python, SQL and Jupyter Notebook were used to analyse investors’ activity, analyse mutual funds and analyse different risk components. Additionally, more advanced data analytics tools such as; Value at Risk (VaR), Conditional VaR (CVaR), investor segmentation and a basic fund recommendation tool were produced.

Key findings resulting from data analysis were presented on an interactive Power BI dashboard in order to further aid the understanding of mutual fund, risk and investor information.

Throughout this project I acquired competencies in data processing, database management, exploratory data analysis, financial analysis, data visualisation and reporting. Moreover, I understood the importance of data quality examination and appraising the efficacy of my data analysis.

Overall I was able to apply my knowledge to effectively analyse a genuine financial area. I also furthered my understanding of how data analytics can be utilised within mutual fund analysis.