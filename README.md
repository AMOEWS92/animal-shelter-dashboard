# Animal Shelter Dashboard

## Overview

An interactive dashboard designed to explore animal shelter
records and identify potential candidates for search-and-rescue
operations.

The application integrates a MongoDB database with a Python-based
web interface, allowing users to filter, analyze, and visualize
animal records.

## Features

- Interactive, searchable, and sortable data table
- Water, mountain, and disaster rescue filters
- Animal outcome filtering
- Dynamic breed distribution chart
- Interactive geographic map
- Reusable MongoDB CRUD module
- Compound database indexing

## Screenshots

### Interactive Dashboard

![Animal Shelter Dashboard](screenshots/dashboard.png)

### Breed Distribution and Geographic Map

![Breed Distribution and Map](screenshots/chart-and-map.png)

## Technologies

- Python 3.11
- MongoDB
- PyMongo
- Dash and JupyterDash
- Pandas
- NumPy
- Plotly
- Dash Leaflet
- Jupyter Notebook

## Project Architecture

- `animal_shelter.py`: Handles database connections and CRUD
  operations.
- `animal_shelter_dashboard.ipynb`: Handles data processing,
  interface layout, visualization, and interactive callbacks.
- `config.example.py`: Provides a template for local database
  configuration.
- `assets/`: Contains supporting dashboard images.
- `requirements.txt`: Lists project dependencies.

Database operations are separated from the user interface to
promote modularity, maintainability, and code reuse.

## Getting Started

1. Clone the repository.
2. Install the required Python dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start a local MongoDB instance.
4. Create a database named `AAC` and a collection named `animals`.
5. Import a compatible Austin Animal Center shelter outcomes
   dataset. Ensure that `location_lat`, `location_long`, and
   `age_upon_outcome_in_weeks` are imported as numeric values.
6. Create `config.py` using `config.example.py` as a template.
7. Open `animal_shelter_dashboard.ipynb` in VS Code or Jupyter
   Notebook.
8. Run the notebook cells and open the dashboard at:

   http://127.0.0.1:8061

## Dataset

The application was developed using a sample of 10,000 Austin
Animal Center shelter records. The dashboard displays up to
5,000 records per query.

The dataset is not included in this repository.

## Development Skills

This project demonstrates:

- Client-server architecture
- Database integration and querying
- Object-oriented programming
- Modular software design
- Interactive data visualization
- Event-driven application development
- Error handling and debugging

## Author

August Moews