# Automated CI/CD Deployment Platform

An automated CI/CD pipeline for building, testing, scanning, and publishing a Docker-based Nginx web application.

This project demonstrates how DevOps tools and practices can automate application delivery while improving deployment consistency and container security.

## Technologies Used

- **Docker** – Containerization of the web application.
- **Docker Compose** – Container deployment and health monitoring.
- **Nginx** – Web server for hosting the static application.
- **Git & GitHub** – Version control and source code management.
- **GitHub Actions** – CI/CD workflow automation.
- **Python & Pytest** – Automated HTTP integration testing.
- **Trivy** – Docker image vulnerability scanning.
- **Docker Hub** – Container image registry.
- **Docker Buildx** – Image building and build cache management.

## CI/CD Pipeline

The GitHub Actions workflow automates the following stages:

1. **Checkout Code** – Retrieves the project source code.
2. **Set Up Python** – Configures the Python testing environment.
3. **Build Docker Image** – Builds the application image using Docker Buildx.
4. **Validate Nginx Configuration** – Checks the Nginx configuration for errors.
5. **Security Scanning** – Scans the Docker image using Trivy for HIGH and CRITICAL vulnerabilities.
6. **Start Container** – Starts the application using Docker Compose for integration testing.
7. **Run Automated Tests** – Executes HTTP integration tests using Pytest.
8. **Publish Docker Image** – Pushes the image to Docker Hub with `latest` and commit SHA tags on successful pushes to the `main` branch.

## Run Locally

### Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose
- Python 3.12 or later

### 1. Build the Docker image

```bash
docker compose build
```

### 2. Start the application

```bash
docker compose up -d
```

### 3. Access the application

Open your browser and visit:

http://localhost:8080

### 4. Check application health

```bash
curl http://localhost:8080/health
```

Expected response:

```text
healthy
```

### 5. Stop the application

```bash
docker compose down
```

## Automated Testing

The project includes HTTP integration tests using Pytest.

### 1. Create a Python virtual environment

```bash
python3 -m venv .venv
```

### 2. Activate the environment

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements-test.txt
```

### 4. Run tests

Make sure the Docker Compose application is running, then execute:

```bash
pytest -v
```

The tests verify:

- Homepage HTTP status code.
- Homepage content.
- Health endpoint HTTP status code.
- Health endpoint response.

## Docker Hub

The CI/CD pipeline publishes Docker images to Docker Hub after successful workflow execution on pushes to the `main` branch.

Published image tags:

- `latest` – Latest image from the main branch.
- `<commit-sha>` – Image associated with a specific Git commit.

Docker Hub repository:

https://hub.docker.com/r/thanujg/automated-cicd-deployment-platform

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   └── index.html
├── nginx/
│   └── default.conf
├── tests/
│   └── test_app.py
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements-test.txt
└── README.md
```

## Docker Image Security

This project uses Trivy to scan the Docker image for known vulnerabilities.

The CI/CD pipeline:

- Scans operating system and library packages.
- Checks for HIGH and CRITICAL vulnerabilities.
- Ignores vulnerabilities without an available fix.
- Fails the workflow if matching vulnerabilities are detected.

### Vulnerability Remediation

During development, a HIGH severity vulnerability was identified in an Alpine Linux package.

The Dockerfile was updated to upgrade Alpine packages:

```dockerfile
RUN apk upgrade --no-cache
```

After rebuilding the image, the scan reported zero HIGH and CRITICAL vulnerabilities at that verification point.

## Project Objectives

- Automate the Docker image build process.
- Implement automated HTTP integration testing.
- Validate Nginx configuration before deployment.
- Integrate container vulnerability scanning into the CI/CD pipeline.
- Publish Docker images to Docker Hub.
- Deploy and monitor the container using Docker Compose.
- Improve deployment reliability through automation and health checks.

## Author

**Gayan Hennayake**

Computer Science and Technology Undergraduate

GitHub: https://github.com/Thanuj-g
