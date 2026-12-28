
# Flask REST API - E-commerce Product Catalogue

## Project Overview
A Python Flask REST API designed to manage 10,000 E-commerce product records using JSON data storage.

## Features
- REST API using Flask.
- GET and POST methods.
- JSON request and response handling.
- 10,000 product records.
- Product searching and filtering.
- Product validation.
- Duplicate ID protection.
- JSON data persistence.
- Execution-time measurement.
- Automated API tests.
- External configuration.

## Technologies
- Python
- Flask
- JSON
- Pytest

## Installation

```bash
python -m venv venv
pip install -r requirements.txt
```

Activate the virtual environment before continuing.

## Run Application

```bash
python run.py
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | API status |
| GET | /products | All products |
| GET | /products/1 | Product by ID |
| POST | /products | Add product |
| GET | /products/summary | Inventory summary |
| GET | /products/price | Filter by price |

## Run Tests

```bash
python -m pytest -v
```

## Author
Aditya Zunjare
