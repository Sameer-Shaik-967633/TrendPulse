# TrendPulse

**Social Media Trend Intelligence & Automated Email Digest**

TrendPulse is a backend application that collects trending content from social media platforms, analyses and structures the findings, and delivers scheduled trend reports through email.

## Project Goals

- Discover trending hashtags, topics and Instagram Reels.
- Track trends across Telangana and India.
- Generate morning and evening trend reports.
- Deliver reports through email.
- Support multiple external providers through interchangeable adapters.
- Remain testable without depending on external services.

## Architecture

The application follows **Hexagonal Architecture (Ports and Adapters)**.

The core business logic is isolated from external systems such as:

- Perplexity AI – trend research provider.
- Gmail – email delivery provider.
- Scheduler – scheduled execution.

External integrations communicate with the application through well-defined ports and adapters.

### Architecture Principles

1. Dependency Inversion Principle.
2. Separation of Concerns.
3. Single Responsibility Principle.
4. Interface-based programming.
5. Dependency Injection.
6. Open/Closed Principle.

## Planned Design Patterns

| Pattern | Intended usage |
|---|---|
| Adapter | Integrating Perplexity and Gmail |
| Strategy | Switching between providers |
| Dependency Injection | Supplying implementations to use cases |
| Factory | Creating configured provider instances |
| Repository | Abstracting persistence, if introduced |

## Development Strategy

**Phase 1 – Foundation**
- Project setup.
- Define domain models.
- Define application ports.
- Implement mock adapters.

**Phase 2 – Core Business Logic**
- Trend collection.
- Trend filtering and ranking.
- Report generation.

**Phase 3 – External Integrations**
- Perplexity API integration.
- Gmail integration.

**Phase 4 – Automation**
- Scheduled execution.
- Morning and evening email delivery.

**Phase 5 – Production Readiness**
- Logging and monitoring.
- Error handling and retries.
- Automated testing.
- Deployment.

## Engineering Documentation

Important architecture decisions, design patterns, trade-offs and implementation notes will be maintained under `/docs`.

## Technology Stack

- Python
- FastAPI
- Pydantic
- Pytest
- GitHub Actions
- Perplexity API
- Gmail API

## Current Status

🚧 Initial project setup and architecture design.