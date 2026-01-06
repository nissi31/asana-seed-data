# Asana Seed Data Simulation

This project generates a realistic SQLite dataset that simulates how a mid-sized B2B SaaS company uses Asana for project and task management.

The goal of this dataset is to serve as seed data for evaluating and training computer-use AI agents on enterprise workflows.

## Setup

1. Create a virtual environment (optional but recommended)
2. Install dependencies:
    pip install -r requirements.txt

3. Run the data generator:
    python src/main.py


This will create a SQLite database at `output/asana_simulation.sqlite`.

## Notes

- The dataset is synthetic but follows realistic usage patterns.
- Data generation logic is rule-based and reproducible.
- Schema definitions are located in `schema.sql`.