# Week 4 Task - Data Cleaning with Pandas and NumPy

## Overview
This repository contains the Week 4 internship task.
The main goal of this task is to clean a messy sales dataset using Pandas and solve basic NumPy problems.

## Files in this Repository
- `week4_task.py` - Pandas data cleaning task
- `numpy_task.py` - NumPy questions 1 to 7
- `Cleaned_Sample_data.xlsx` - Cleaned dataset after processing

## Part 1: Data Cleaning with Pandas

### Dataset
- File: `Sample_data.xlsx`
- Rows: 700
- Columns: 16

### Steps Done
1. Loaded the dataset using Pandas
2. Checked shape, missing values, and duplicate rows
3. Filled 53 missing values in `Discount Band` with `No Discount`
4. Filtered rows where `Sales > 0`
5. Created new columns:
   - `Profit Margin = (Profit / Sales) * 100`
   - `Total Cost = COGS + Discounts`
6. Saved the cleaned data as `Cleaned_Sample_data.xlsx`
7. Created a bar chart for `Sales by Product` using Matplotlib and Seaborn

## Part 2: NumPy Questions

1. Created 1-D array of first 10 natural numbers
2. Created 2-D array of shape (2, 3)
3. Created 3-D array of shape (2, 2, 3)
4. Converted 1-D array into 2-D array using `reshape()`
5. Applied vectorization - addition and multiplication on two 2-D arrays
6. Created 5x2 integer array from 100 to 200 with difference of 10 using `arange()`
7. Sorted NumPy array by second row and by second column using `argsort()`

## Tools Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

## How to Run
```bash
pip install pandas numpy matplotlib seaborn openpyxl
python week4_task.py
python numpy_task.py
