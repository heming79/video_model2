CREATE DATABASE IF NOT EXISTS model_analyze CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'model_analyze'@'%' IDENTIFIED BY 'model_anal2026yze';

GRANT ALL PRIVILEGES ON model_analyze.* TO 'model_analyze'@'%';

FLUSH PRIVILEGES;
