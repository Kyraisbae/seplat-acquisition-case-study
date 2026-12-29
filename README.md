# seplat-acquisition-case-study
Did the SEPNU acquisition improve Seplat Energy's performance?

My Google Data Analytics capstone case study, by Annabelle Ugonna Felix-Uche.

The question

In December 2024, Seplat Energy acquired Mobil Producing Nigeria Unlimited, now SEPNU. Did this improve its production and financial performance?

Key findings (2024 to 2025)
Production rose 148% and revenue 144%, despite a lower oil price.
Profit after tax rose only 13%.
Compared with Seplat and SEPNU combined in 2024, production rose about 11% but adjusted EBITDA fell about 6%. Lower oil prices appear to be an important factor.
Net debt fell 25%.

Conclusion: the acquisition made Seplat far larger, but it has not yet made it much more profitable.

What is in this repository
Folder or file	Contents
report/	The case study
data/	My Excel workbook of 2021–2025 figures and charts
code/seplat_simulator.py	2026 scenarios using Monte Carlo simulation
code/claim_tester.py	Checks the case study claims
code/seplat_v2.py	Experimental model that learns from past quarters
code/seplat_quarterly_2021_2026.csv	Quarterly figures used by seplat_v2.py
How to run the code

You need Python 3. No extra libraries are required.

cd code
python seplat_simulator.py

Replace the file name to run another script.

Data sources
Seplat Energy results and reports: quarterly and full-year reports, 2021 to September 2026. The reports belong to Seplat, so I link to them instead of copying them here.
FRED, Global price of Brent Crude: quarterly Brent prices in the CSV.
U.S. Energy Information Administration: Brent spot prices behind the Q4 estimate (accessed through a third-party summary; December is partial).
Q4 2026 prediction

Made in December 2026, before Seplat published the result: about US$916 million in revenue, assuming 145,000 boepd, Brent at US$104 and a ratio of 0.66.

What I learned from testing

The learning model (version 2) did worse than the simple one. For Q1 to Q3 2026, its average EBITDA miss was 29%, against 3% for a quarterly version of the simple model. This is a very small test.

Limitations
There is only one full year of results since the acquisition.
Figures are company-reported.
The scenarios and estimates are not forecasts or investment advice.
