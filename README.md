# MySQL Event Tracker

A Python application that monitors database events using a producer-consumer pattern. The application tracks changes in a MySQL database table and processes these events asynchronously.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Schema](#database-schema)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Logging](#logging)
- [Environment Variables](#environment-variables)

## Overview

The MySQL Event Tracker is designed to monitor a specific database table (`csv_events`) for unprocessed events. It uses a producer-consumer pattern where:

1. The **Event Producer** periodically polls the database for unprocessed events
2. Events are placed in a queue
3. The **Event Consumer** processes events from the queue
4. Processed events are marked as complete in the database

## Architecture

The application follows a producer-consumer architecture pattern with the following components:

```
┌─────────────────┐    ┌──────────────┐    ┌─────────────────┐
│   Database      │    │              │    │   Event         │
│   (MySQL)       │───▶│  Producer    │───▶│   Consumer      │
│  csv_events     │    │              │    │                 │
└─────────────────┘    └──────────────┘    └─────────────────┘
                              │                      │
                              ▼                      ▼
                       ┌──────────────┐    ┌─────────────────┐
                       │   Queue      │    │ Event Processor │
                       └──────────────┘    └─────────────────┘
```

## Project Structure

```
mysql-event-tracker/
├── configs/
│   ├── config.py           # Base configuration classes
│   ├── constants.py        # Application constants and enums
│   ├── env_config.py       # Environment-based configuration loader
│   └── logging_config.py   # Logging configuration
├── lib/
│   ├── database/
│   │   ├── database.py     # Database connection and operations
│   │   └── named_queries.py# SQL queries
│   ├── event.py            # Event data model
│   ├── event_consumer.py   # Event consumer implementation
│   └── event_producer.py   # Event producer implementation
├── .env                   # Environment variables
└── main.py               # Application entry point
```

## Prerequisites

- Python 3.7+
- MySQL database
- Python packages listed in requirements (installable via pip)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd mysql-event-tracker
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your MySQL database with the required table (see [Database Schema](#database-schema))

4. Configure environment variables (see [Configuration](#configuration))

## Configuration

The application uses environment variables for configuration. Copy the `.env.example` file to `.env` and adjust the values:

```env
APP_ENV=LOCAL

DB_HOST=localhost
DB_PORT=3306
DB_NAME=test
DB_USERNAME=test
DB_PASSWORD=test

LOGGER_DIR=logs
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `APP_ENV` | Application environment (LOCAL, DEV, PROD) | LOCAL |
| `DB_HOST` | MySQL database host | localhost |
| `DB_PORT` | MySQL database port | 3306 |
| `DB_NAME` | MySQL database name | test |
| `DB_USERNAME` | MySQL username | None |
| `DB_PASSWORD` | MySQL password | None |
| `LOGGER_DIR` | Directory for log files | logs |

## Database Schema

The application expects a table named `csv_events` with the following structure:

```sql
CREATE TABLE csv_events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    csv_data_id INT,
    event_type VARCHAR(50),
    data JSON,
    produced BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Usage

Run the application with:

```bash
python main.py
```

To stop the application, press `Ctrl+C`.

## How It Works

1. **Initialization**: The application loads configuration from environment variables and establishes a database connection pool.

2. **Producer Operation**:
   - Every 60 seconds, the producer queries the database for unprocessed events (`produced = 0`)
   - Found events are placed in a queue
   - The events are then marked as processed (`produced = 1`) in the database

3. **Consumer Operation**:
   - Continuously checks the queue for events
   - Processes each event as it becomes available
   - Marks queue tasks as complete

4. **Graceful Shutdown**:
   - Handles SIGINT and SIGTERM signals
   - Stops producer and consumer threads cleanly
   - Ensures all resources are properly released

## Logging

The application logs information to both console and file:

- Console output for immediate feedback
- File output in the `logs/app.log` file for persistent storage

Log format:
```
YYYY-MM-DD HH:MM:SS - module_name [LEVEL]: message
```

Log levels used:
- INFO: General application flow information
- ERROR: Error conditions
- WARNING: Warning conditions

## Event Processing

Events are processed by the `event_processor` function in `main.py`. Customize this function to implement your specific event handling logic.

Currently, the processor simply logs the received event:
```python
def event_processor(event: DbEvent):
    logger.info(f"Event received: ID={event.id}, Type={event.event_type}")
```