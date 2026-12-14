-- Create Table Schema for ev_market
USE evision;

DROP TABLE IF EXISTS ev_market;

CREATE TABLE ev_market (
    id INT AUTO_INCREMENT PRIMARY KEY,
    year INT,
    state VARCHAR(100),
    vehicle_category VARCHAR(100),
    ev_type VARCHAR(100),
    manufacturer VARCHAR(150) NULL,
    registrations INT
);
