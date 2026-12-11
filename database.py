import mysql.connector
def save_prices_to_mysql(dataframe):

    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="stock_analyzer"
    )

    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_prices (
            id INT AUTO_INCREMENT PRIMARY KEY,
            date DATE,
            price FLOAT
        )
    """)

    for index, row in dataframe.iterrows():

        sql = "INSERT INTO stock_prices (date, price) VALUES (%s, %s)"

        cursor.execute(sql, (row["Date"], row["Close"]))

    db.commit()

    cursor.close()
    db.close()

    print("Stock prices saved successfully!")
