# Agentic AI Engineering

**Muhammad Ilyas** · BS Artificial Intelligence · Applied AI & business automation

![Progress](https://img.shields.io/badge/lectures-3%2F60-2563eb) ![Platform](https://img.shields.io/badge/platform-n8n-ea4b71) ![Status](https://img.shields.io/badge/status-learning%20in%20public-0d9488)

A practical, project-driven journey from workflow automation to reliable AI agents. This portfolio documents hands-on development, testing, integration and commercial use cases. The goal is to build demonstrable skills, not just collect tutorials.

## Project showcase

| Project | What it demonstrates | Evidence |
| --- | --- | --- |
| [L01 — Café Stock Alert](01-automation-foundations/L01-cafe-stock-alert/) | Manual triggers, field mapping, numeric conditions, branching | Both paths demonstrated; acceptance checks incomplete |
| [L02 — Café Inventory Report](01-automation-foundations/L02-cafe-inventory-report/) | JSON arrays, Split Out, expressions, per-item branching | Seven-node workflow executed; sample checks passed |
| [L03 — Café Inventory Intelligence](01-automation-foundations/L03-cafe-inventory-intelligence/) | Filtering, sorting, limiting, aggregation and full-inventory statistics | Nine nodes executed; both reporting paths demonstrated |

## Current milestone

**3 of 60 planned lectures** completed as learning sessions. Three rule-based automation projects implemented locally. L03 ranks two restocking priorities and summarizes all five products: 16 units of shortage and PKR 14,900 potential sales value. These are fictional data and not actual business results.

```mermaid
flowchart LR
    A[Manual trigger] --> B[Inventory JSON]
    B --> C[Split products]
    C --> D[Calculate values]
    D --> E{Stock below threshold?}
    E -->|Yes| F[Restock required]
    E -->|No| G[Stock sufficient]
```

## Learning path

[Roadmap](ROADMAP.md) · [Progress and verification](PROGRESS.md)

- Automation and structured data
- APIs, webhooks and external tools
- LLM-powered agents and tool calling
- RAG and memory
- Deployment, evaluation and security
- Commercial use cases and client delivery

## How to reproduce

Install a compatible version of n8n using its [official installation guide](https://docs.n8n.io/hosting/installation/). Create a local workspace, import a project workflow JSON and execute manually. See each project's README for sample data and expected behavior. No AI model or API key is needed for the first three projects. Import copies have not been independently run in a clean instance.

## Engineering principles

Build small, test behavior, document limitations, protect credentials, and add human approval for consequential actions. Early projects use fixed rules rather than LLMs. Production readiness requires additional validation, monitoring and integration.

Full lecture packages and instructor-only materials are kept private. No license has been selected for redistribution of this repository.
