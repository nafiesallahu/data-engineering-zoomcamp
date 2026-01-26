# Data Engineering Zoomcamp

This repository contains projects and exercises from the Data Engineering Zoomcamp course.

## Description

A comprehensive data engineering bootcamp covering modern data pipeline technologies, cloud platforms, and best practices for building scalable data systems.

## Topics Covered

- Data ingestion and extraction
- Data warehousing
- ETL/ELT pipelines
- Cloud platforms (AWS, GCP, Azure)
- Containerization with Docker
- Orchestration with Apache Airflow
- Data lakes and lakehouses
- Streaming data processing
- SQL and NoSQL databases
- Big data technologies
- Data modeling
- Analytics and visualization

## Prerequisites

- Python 3.8+
- Docker and Docker Compose
- Git
- Basic knowledge of SQL
- Familiarity with command line tools

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/data-engineering-zoomcamp.git
   cd data-engineering-zoomcamp
   ```

2. Set up a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
data-engineering-zoomcamp/
├── week_1/                 # Introduction to data engineering
├── week_2/                 # Data ingestion
├── week_3/                 # Data warehousing
├── week_4/                 # Analytics engineering
├── week_5/                 # Batch processing
├── week_6/                 # Streaming
├── week_7/                 # Project
├── docker/                 # Docker configurations
├── scripts/                # Utility scripts
├── notebooks/              # Jupyter notebooks
├── data/                   # Sample datasets
├── dags/                   # Airflow DAGs
└── terraform/              # Infrastructure as code
```

## Technologies Used

- **Programming Languages**: Python, SQL
- **Databases**: PostgreSQL, BigQuery, MongoDB
- **Cloud Platforms**: Google Cloud Platform, AWS
- **Containerization**: Docker, Docker Compose
- **Orchestration**: Apache Airflow, Prefect
- **Data Processing**: Apache Spark, Kafka
- **Infrastructure**: Terraform
- **Version Control**: Git

## Getting Started

1. Follow the weekly modules in order
2. Complete the homework assignments
3. Work on the capstone project
4. Deploy your solutions to the cloud

## Course Resources

- [Course Website](https://github.com/DataTalksClub/data-engineering-zoomcamp)
- [Course Repository](https://github.com/DataTalksClub/data-engineering-zoomcamp)
- [Community Slack](https://datatalks.club/slack.html)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- DataTalks.Club team for organizing the course
- Instructors and teaching assistants
- The data engineering community

---

*This repository is part of the Data Engineering Zoomcamp by DataTalks.Club*

## Module 1 Homework: Docker & SQL (Solutions)

### How to reproduce (no answers)

#### Q1 (pip version in `python:3.13`)

Run the container and check `pip --version`:

```bash
docker run -it --rm --entrypoint bash python:3.13
pip --version
```

#### Q2 (docker-compose networking)

In `docker-compose`, pgAdmin should connect to Postgres using:

- the **service name** (the key under `services:`) as the hostname
- the **container port** (the right-hand side of the `ports:` mapping) as the port

### Repro: download data

Homework command uses `wget`, but `curl` also works:

```bash
mkdir -p data
curl -L -o data/green_tripdata_2025-11.parquet https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet
curl -L -o data/taxi_zone_lookup.csv https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv
```

### Repro: run SQL with DuckDB

Install DuckDB and compute Q3–Q6:

```bash
python -m pip install duckdb
python module1_homework/solve_hw1.py --trips data/green_tripdata_2025-11.parquet --zones data/taxi_zone_lookup.csv
```

The SQL used is in `module1_homework/queries.sql`.