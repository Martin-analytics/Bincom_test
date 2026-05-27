Note on Question 6 (PostgreSQL)
Question 6 requires saving the output to a PostgreSQL database. To ensure this script runs seamlessly on any machine without crashing, the database connection is wrapped in a try/except block.

If you wish to test the database insertion locally, please ensure PostgreSQL is installed and configure the following environment variables before running the script:

DB_NAME (default: bincom_db)

DB_USER (default: postgres)

DB_PASS (default: your_password)

DB_HOST (default: localhost)