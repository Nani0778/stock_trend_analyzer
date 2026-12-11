"""Optional MySQL storage for the Stock Trend Analyzer.

Configure DB_HOST, DB_USER, DB_PASSWORD, and DB_NAME as environment variables
before using save_prices_to_mysql().
"""
import os
import mysql.connector

def save_prices_to_mysql(dataframe):
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "stock_analyzer"),
    )
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_prices (
            record_id INT AUTO_INCREMENT PRIMARY KEY,
            trade_date DATE NOT NULL UNIQUE,
            closing_price DECIMAL(12, 2) NOT NULL
        )
    """)
    rows = [
        (row.Date.strftime("%Y-%m-%d"), float(row.Close))
        for row in dataframe[["Date", "Close"]].itertuples(index=False)
    ]
    cursor.executemany("""
        INSERT INTO stock_prices (trade_date, closing_price)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE closing_price = VALUES(closing_price)
    """, rows)
    connection.commit()
    cursor.close()
    connection.close()
    return len(rows)
