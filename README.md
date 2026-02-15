# Multi-Agent AI Orchestration System

## Overview

This project implements a production-ready, multi-agent AI orchestration system built using modern distributed backend architecture.

The system enables multiple specialized AI agents to collaboratively solve complex tasks through a structured workflow. It uses asynchronous execution, persistent storage, real-time updates, and containerized services to simulate a real-world production AI backend.

This project demonstrates:

- Multi-agent orchestration
- Async task execution
- Persistent storage
- Real-time WebSocket updates
- Docker-based microservice architecture
- Production-safe configuration



## Architecture

### High-Level Flow

User → FastAPI API → Celery Worker → LangGraph Agent Workflow → PostgreSQL  
Real-time updates are delivered via WebSocket.

### Services

| Service | Purpose |
|----------|----------|
| API (FastAPI) | Handles HTTP requests & WebSocket connections |
| Worker (Celery) | Executes long-running AI workflows |
| Redis | Message broker & caching layer |
| PostgreSQL | Persistent task storage |
| LangGraph | Multi-agent orchestration engine |



## Multi-Agent Workflow

The system defines a graph of specialized agents:

1. Research Agent – Gathers relevant information
2. Draft Agent – Generates structured content
3. Review Agent – Refines and improves output

Each agent operates as a node in a LangGraph state graph. The workflow moves sequentially:

Research → Draft → Review → WAITING_APPROVAL

After human approval:

WAITING_APPROVAL → COMPLETED



## Features

- Multi-agent orchestration using LangGraph
- Asynchronous task execution with Celery
- Redis as message broker
- PostgreSQL persistent database
- WebSocket-based real-time updates
- Docker Compose multi-service deployment
- Health checks for all services
- Structured logging to `logs/agent_activity.log`
- Unit test support
- Secure environment variable handling
- Fully containerized deployment



## Project Structure



multi-agent-system/
│
├── app/
│   ├── agents/
│   ├── core/
│   ├── tasks/
│   ├── api/
│   ├── main.py
│   └── celery_app.py
│
├── docker/
│   ├── api.Dockerfile
│   └── worker.Dockerfile
│
├── logs/
│   └── agent_activity.log
│
├── tests/
│
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md



## Environment Configuration

Copy the example file:


cp .env.example .env



Then add your LLM provider API key:



LLM_API_KEY=your_real_api_key_here



⚠ Do NOT commit `.env` to version control.



## Running the Application

Make sure Docker Desktop is running.

Start the entire system:



docker compose up --build


Access API documentation:


[http://localhost:8000/docs](http://localhost:8000/docs)


## API Endpoints

### Start Task

POST `/tasks`

Request Body:

{
  "input": "Impact of AI in healthcare"
}


Response:


{
  "task_id": "uuid"
}



### Get Task Status

GET `/tasks/{task_id}`

Response:


{
  "status": "WAITING_APPROVAL",
  "result": "...",
  "approved": false
}




### Approve Task

POST `/tasks/{task_id}/approve`



### WebSocket Real-Time Updates

Connect to:


ws://localhost:8000/ws/{task_id}


The server pushes task updates every 2 seconds.



## Logging

All agent activity is logged to:


logs/agent_activity.log


Logs include:

* Task start
* Workflow completion
* Approval events
* Errors (if any)



## Health Checks

Each service includes Docker health checks:

* PostgreSQL – `pg_isready`
* Redis – `redis-cli ping`
* API – HTTP root endpoint
* Worker – waits for dependencies

Startup order is enforced using service health conditions.



## Testing

Basic API tests are included in the `tests/` directory.

To run tests inside the container:


docker exec -it agent_api pytest




## Security Practices

* No secrets committed
* Uses `.env` for configuration
* `.gitignore` excludes sensitive files
* No hardcoded API keys
* Containers isolated via Docker network



## Production Readiness Features

* Persistent PostgreSQL storage
* Stateless API container
* Async background execution
* Real-time updates
* Structured logging
* Containerized deployment
* Health monitoring
* Scalable worker architecture



## Scalability

The system supports horizontal scaling:

* Multiple worker replicas
* Redis-based distributed queue
* Stateless API containers
* External database persistence

Example scaling workers:

docker compose up --scale worker=3


## Technologies Used

* Python 3.11
* FastAPI
* Celery
* Redis
* PostgreSQL
* SQLAlchemy
* LangGraph
* LangChain
* Docker
* Docker Compose



## Future Improvements

* Add authentication & authorization
* Add monitoring (Prometheus + Grafana)
* Add distributed tracing
* Add retry policies
* Implement agent memory persistence
* Add rate limiting
* Deploy to Kubernetes



## Author

Built as a production-grade multi-agent backend system to demonstrate advanced AI orchestration and distributed systems engineering.


## License

This project is for educational and portfolio demonstration purposes.

