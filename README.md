# Stock Trend Analyzer and Predictor

A beginner-friendly Python project that explores historical stock closing prices and demonstrates a basic machine-learning classification workflow.

## Features
- Reads a CSV containing `Date` and `Close` columns.
- Calculates daily return, five-day return, and moving-average gap.
- Trains a Logistic Regression model to classify whether the next session's close is higher or lower.
- Shows a simple chronological test-set accuracy and a chart.
- Allows the user to upload another CSV.

## Tools
Python, Pandas, NumPy, Matplotlib, Scikit-learn, Streamlit.

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the application:
   ```bash
   streamlit run app.py
   ```

## Input format
CSV columns must be named `Date` and `Close`. See `data/sample_stock_prices.csv`.

## Important note
The included data is generated sample data, not live market data. The model is an educational demonstration, not a reliable trading system or investment recommendation. Test the application and understand the code before presenting it as your work.


## Optional MySQL storage
The project includes `database.py` and `stock_schema.sql` for storing uploaded price records in MySQL.
1. Install the additional connector with `pip install mysql-connector-python`.
2. Run `stock_schema.sql` in MySQL Workbench.
3. Set the environment variables `DB_HOST`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME`.
4. From your own Python code, call `save_prices_to_mysql(dataframe)` after preparing a DataFrame with `Date` and `Close` columns.

Keep database passwords out of GitHub. The optional database function should be tested with your own MySQL server before you describe it as working.
