# Flask REST API with SQLite

A task management REST API built using Python, Flask, and SQLite. The API supports CRUD operations, JSON request and response handling, input validation, and HTTP status codes.

## Architecture

The project uses GitHub Actions for automated testing, container
building, publishing, and deployment to AWS EC2.

### Architecture Diagram

```mermaid
flowchart TD
    A["Developer"] --> B["GitHub Repository"]
    B --> C["GitHub Actions CI/CD"]
    C --> D["Install Dependencies"]
    D --> E["Run Pytest"]
    E --> F["Build Docker Image"]
    F --> G["GitHub Container Registry"]
    F --> H["AWS OIDC Authentication"]
    H --> I["Upload Source ZIP to S3"]
    H --> J["AWS Systems Manager SSM"]
    G --> J
    J --> K["Amazon EC2"]
    K --> L["Docker Container"]
    L --> M["Flask REST API"]
    M --> N["SQLite Database"]
    M --> P["Prometheus Metrics"]
    P --> Q["Prometheus"]
    Q --> R["Grafana Dashboard"]
    J --> S["Deployment Health Check"]
    S --> T["Rollback if Deployment Fails"]
```

## Features

- Create tasks using POST
- Retrieve all tasks using GET
- Retrieve an individual task using GET
- Update tasks using PUT
- Delete tasks using DELETE
- Validate request data
- Return appropriate HTTP status codes
- Persist task data using SQLite

## Technology Stack

| Category                | Technologies                                  |
| ----------------------- | --------------------------------------------- |
| Backend                 | Python, Flask                                 |
| Database                | SQLite                                        |
| API Documentation       | Swagger UI, Flasgger, OpenAPI                 |
| Testing                 | Pytest                                        |
| Containerization        | Docker                                        |
| Container Registry      | GitHub Container Registry (GHCR)              |
| CI/CD                   | GitHub Actions                                |
| Cloud                   | AWS EC2, S3, IAM, OIDC, Systems Manager (SSM) |
| Infrastructure as Code  | Terraform (EC2 provisioning)                  |
| Container Orchestration | Kubernetes                                    |
| Monitoring              | Prometheus, Grafana                           |
| Version Control         | Git, GitHub                                   |

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/BhumikaBadiger/flask-api-sqlite.git
cd flask-api-sqlite
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

The API will run locally at `http://127.0.0.1:5000`.

## API Endpoints

| Method | Endpoint           | Description        |
| ------ | ------------------ | ------------------ |
| GET    | `/health`          | Health check       |
| POST   | `/tasks`           | Create a task      |
| GET    | `/tasks`           | Retrieve all tasks |
| GET    | `/tasks/<task_id>` | Retrieve one task  |
| PUT    | `/tasks/<task_id>` | Update a task      |
| DELETE | `/tasks/<task_id>` | Delete a task      |

## Example Request

POST `/tasks`

```json
{
  "title": "Learn AWS"
}
```

Example response:

```json
{
  "id": 1,
  "title": "Learn AWS",
  "completed": false
}
```

## CI/CD Pipeline and Deployment

The project uses GitHub Actions to automate testing, Docker image creation, publishing, and deployment.

### Pipeline Workflow

1. Developer pushes code to the `main` branch.
2. GitHub Actions checks out the repository.
3. Python dependencies are installed.
4. Automated tests are executed using Pytest.
5. Docker image is built.
6. Docker image is published to GitHub Container Registry (GHCR).
7. GitHub Actions authenticates with AWS using OpenID Connect (OIDC).
8. Source code archive is uploaded to Amazon S3.
9. AWS Systems Manager (SSM) executes deployment commands on EC2.
10. The new container is started and its health endpoint is verified.
11. If deployment health checks fail, the workflow attempts to restore the previous container image.

### Deployment Architecture

- **Container Registry:** GitHub Container Registry
- **Compute:** Amazon EC2
- **Deployment:** AWS Systems Manager (SSM)
- **Authentication:** GitHub Actions OIDC
- **Artifact Storage:** Amazon S3
- **Health Verification:** Flask `/health` endpoint
- **Container Runtime:** Docker

## API Documentation

Interactive API documentation is available using Swagger UI (Flasgger).

When running the application locally, access:

http://127.0.0.1:5000/apidocs/

The documentation covers:

- GET `/health` — Health check
- GET `/tasks` — Retrieve all tasks
- GET `/tasks/{task_id}` — Retrieve a task
- POST `/tasks` — Create a task
- PUT `/tasks/{task_id}` — Update a task
- DELETE `/tasks/{task_id}` — Delete a task

Swagger supports interactive API testing, request parameters, JSON schemas, and response documentation.

## Automated Testing

The application includes automated API tests using Pytest.

Test coverage includes:

- Health endpoint
- Task creation and retrieval
- Listing tasks
- Updating tasks
- Deleting tasks
- Invalid request handling
- Missing task handling
- HTTP response validation

Run the tests using:

```bash
python -m pytest -v
```

**Latest verified result:** 20 tests passed.

## Monitoring and Observability

Prometheus and Grafana are used to monitor the Flask API deployed on AWS EC2.

### Prometheus

- Collects application metrics through the Flask `/metrics` endpoint.
- Scrapes metrics from the EC2-hosted API.
- Tracks application availability and HTTP request metrics.

### Grafana Dashboard

A custom Grafana dashboard was created using Prometheus as its data source.

The dashboard contains four panels:

1. **API Availability** — monitors whether the Flask API is reachable.
2. **Request Rate** — tracks incoming HTTP requests over time.
3. **P95 Response Latency** — measures the 95th percentile request duration.
4. **HTTP Status Distribution** — visualizes HTTP response codes.

### Monitoring Architecture

Flask API `/metrics` → Prometheus → Grafana Dashboard

## Screenshots

### Swagger API Documentation

<!-- Add Swagger screenshot here -->

### Grafana Monitoring Dashboard

<!-- Add Grafana screenshot here -->

### CI/CD Pipeline

<!-- Add GitHub Actions screenshot here -->

## Project Screenshots

### AWS EC2 Infrastructure

![AWS EC2](screenshots/aws-ec2.png)

### CI/CD Pipeline — GitHub Actions

![GitHub Actions](screenshots/github-actions.png)

### API Monitoring — Grafana

![Grafana Dashboard](screenshots/grafana-dashboard.png)

### API Documentation — Swagger

![Swagger UI](screenshots/swagger-ui.png)

### Automated Testing

![Automated Testing](screenshots/automated_testing.png)

### System Architecture

![System Architecture](screenshots/mermaid-diagram.png)

### AWS EC2 Infrastructure

![AWS EC2](screenshots/aws-ec2.png)

### CI/CD Pipeline — GitHub Actions

![GitHub Actions](screenshots/github-actions.png)

### API Monitoring — Grafana

![Grafana Dashboard](screenshots/grafana-dashboard.png)

### API Documentation — Swagger

![Swagger UI](screenshots/swagger-ui.png)

### Automated Testing

![Pytest Results](screenshots/automated-testing.png)

### System Architecture

![Project Architecture](screenshots/architecture.png)

## Current Limitations

- SQLite is used for database persistence.
- Authentication and authorization are not implemented.
- The current production deployment uses a Docker container on EC2 rather than Kubernetes orchestration.
- Kubernetes manifests are maintained for hands-on deployment practice.

## Infrastructure as Code — Terraform

Terraform is used to provision the AWS EC2 instance hosting the Flask API.

### Resources and Configuration

- AWS provider: HashiCorp AWS provider
- Region: ap-south-2
- EC2 instance: t3.micro
- Existing VPC subnet and security group references
- Terraform outputs for instance ID, public IP, and API health URL

### Terraform Commands

Initialize Terraform:

```bash
terraform init
```

Preview infrastructure changes:

```bash
terraform plan
```

Apply the configuration:

```bash
terraform apply
```

View outputs:

```bash
terraform output
```

## Learning Outcomes

- REST API design and HTTP methods
- JSON serialization and request validation
- SQL CRUD operations
- Error handling and HTTP status codes
- API testing with Postman
- Version control with Git
