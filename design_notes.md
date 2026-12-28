
# API Design Notes

## Project
Flask REST API - E-commerce Product Catalogue

## Architecture

### Flask Application
Creates and configures the REST API.

### Inventory
Manages product records, searching, filtering and JSON storage.

### Validators
Validates incoming product information.

### Routes
Handles HTTP GET and POST requests.

## API Methods

- GET: Retrieve products.
- POST: Add a new product.
- GET by ID: Retrieve an individual product.
- GET summary: Retrieve inventory statistics.

## Data Storage
JSON file-based persistence.

## Security
- Validate incoming JSON.
- Reject invalid product IDs and prices.
- Return appropriate HTTP status codes.
- Keep server debug mode disabled.
- Bind the development server to localhost.
