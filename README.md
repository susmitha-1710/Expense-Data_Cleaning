\# College Club Expense Analytics



\## 1. Project Objective



This project cleans a fictional college club expense dataset, handles missing values and duplicate transactions, calculates category-wise expense totals, and generates a bar chart.



The purpose is to demonstrate basic data cleaning and analysis using Python.



\## 2. Dataset Description



The original dataset is `expense\_data.csv`.



It contains 12 fictional expense records across three categories:



\- Food

\- Travel

\- Stationery



Each record contains:

\- transaction\_id

\- category

\- amount



The dataset includes one accidental duplicate transaction ID, one missing amount, and two different transactions with the same amount.



\## 3. Data Cleaning Method



The following operations were performed:



1\. Read the original CSV using Pandas.

2\. Count the original rows and missing amounts.

3\. Convert the amount column into numeric format.

4\. Identify duplicate records using transaction\_id.

5\. Remove duplicate transaction IDs while retaining the first occurrence.

6\. Replace missing amounts with the median.

7\. Add an amount\_was\_imputed column to identify estimated values.

8\. Calculate category-wise totals using groupby().

9\. Generate a bar chart using Matplotlib.



\### Duplicate Identification



The transaction ID was used to identify duplicate imports.



T001 appeared twice, so the second occurrence was removed.



T002 and T005 both had an amount of ₹300, but they had different transaction IDs. Both transactions were retained because they represent separate expenses.



\### Missing Value Policy



The missing amount for T006 was replaced with the median of the available amounts.



The median was ₹350.



This imputed value is an estimate and is not a verified accounting expense.



\## 4. Actual Results



Original rows: 12



Cleaned rows: 11



Duplicate transactions removed: 1



Missing amounts imputed: 1



Median used: ₹350



Total expenses after cleaning: ₹4,000



\### Category-wise Expense Totals



| Category | Total |

|---|---:|

| Food | ₹2,050 |

| Travel | ₹1,250 |

| Stationery | ₹700 |

| Grand Total | ₹4,000 |



\## 5. Testing Results



Four independent test cases were executed.



| Test ID | Test Case | Actual Result |

|---|---|---|

| TC01 | Normal dataset | PASS |

| TC02 | Empty table | PASS |

| TC03 | All amounts missing | PASS |

| TC04 | Unexpected category | PASS |



The empty dataset and all-missing amount dataset produced useful error messages. An unexpected category was retained with a warning.



The detailed results are available in `test\_report.csv`.



\## 6. Dependencies



\- Python 3.10.11

\- Pandas

\- Matplotlib



Install the dependencies using:



```bash

python -m pip install -r requirements.txt

```



\## 7. Execution Instructions



Open PowerShell in the `independent\_task` directory.



Run the cleaning program:



```bash

python clean\_expenses.py

```



Run the independent tests:



```bash

python test\_expenses.py

```



\## 8. Generated Outputs



\- `clean.csv` – cleaned expense dataset.

\- `category\_totals.png` – category-wise expense bar chart.

\- `test\_report.csv` – independent testing results.



\## 9. Limitations



The dataset contains only 12 fictional transactions. The median-imputed amount is an estimate and may not represent the actual expense.



The program removes repeated transaction IDs by keeping the first occurrence. This assumes transaction IDs are unique and that repeated IDs indicate duplicate imports.



The results should not be treated as verified financial or accounting records.



\## 10. Data Provenance



All expense records in this project are fictional and were created specifically for this practical assignment. No real financial or personal data was used.

