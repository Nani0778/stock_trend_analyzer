CREATE DATABASE IF NOT EXISTS stock_analyzer;
USE stock_analyzer;

CREATE TABLE IF NOT EXISTS stock_prices (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    trade_date DATE NOT NULL UNIQUE,
    closing_price DECIMAL(12, 2) NOT NULL
);
