# Detroit Aero Specs

This repository contains the OpenAPI 3.1.0 specifications for the AeroPulse platform APIs.

## Overview

The AeroPulse platform consists of two main APIs:

1. **Edge API** - Onboard edge computer API for drone operations
2. **Backend API** - Backend API for mission orchestration and data management

## API Specifications

### Edge API (`edge-api-spec.yaml`)

The Edge API provides endpoints for:
- **Specs**: Drone/payload and edge capability introspection
- **Models**: Model discovery, upload, and activation
- **Detection**: Realtime inference control
- **Jobs**: Mission/job lifecycle management on the edge
- **Reports**: Site/job reports & retrieval
- **Compliance**: FAA/BlueUAS/NDAA compliance specs & attestations
- **Maintenance**: Archiving, cleanup, and log export
- **Health**: Basic health/status endpoints

**Base URLs:**
- `http://{edge_ip}:8080` - Edge device (LAN/WiFi)
- `https://{edge_host}` - Edge device (TLS)

**Authentication:** JWT Bearer tokens

### Backend API (`backend-api-spec.yaml`)

The Backend API provides endpoints for:
- **Missions**: Mission creation & configuration (edges, schedule, scope)
- **Ingestion**: Mission data ingestion from edge devices
- **Dispatch**: Start/stop agentic dispatch pipelines
- **Agents**: Agent catalog, status, and per-agent reports
- **Reports**: Dispatch/mission reporting and outputs
- **Compliance**: Compliance specs, attestations, evidence
- **Maintenance**: Archive, cleanup, retention
- **Health**: Service health endpoints

**Base URLs:**
- `https://api.aeropulse.ai` - Production
- `https://{env}.api.aeropulse.ai` - Environment-specific (default: dev)

**Authentication:** JWT Bearer tokens

## Setup

### Prerequisites

- Python 3.7 or higher

### Installation

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/rjain15/detroit-aero-specs.git
   cd detroit-aero-specs
   ```

2. **Create and activate a Python virtual environment**:
   ```bash
   # Create virtual environment
   python3 -m venv venv
   
   # Activate virtual environment
   # On macOS/Linux:
   source venv/bin/activate
   
   # On Windows:
   # venv\Scripts\activate
   ```

3. **Install dependencies** (optional, for validation tools):
   ```bash
   pip install -r requirements.txt
   ```

## Documentation

### Quick Links - All Documentation

**📚 API Specifications & Swagger Documentation:**
- **[Edge API Swagger Docs](docs/edge-api-docs.html)** - Interactive API documentation for Edge API
- **[Backend API Swagger Docs](docs/backend-api-docs.html)** - Interactive API documentation for Backend API
- **[Edge API Specification (JSON)](edge-api-spec.yaml)** - Raw OpenAPI 3.1.0 spec file
- **[Backend API Specification (JSON)](backend-api-spec.yaml)** - Raw OpenAPI 3.1.0 spec file

**🎨 UI/UX Design Documentation:**
- **[Design Documentation Overview](design/README.md)** - Complete UI/UX design documentation index
- **[MVP Information Architecture](design/01-mvp-information-architecture.md)** - Navigation structure and hierarchy
- **[Data Objects (UI-level)](design/02-data-objects-ui-level.md)** - First-class UI entities and CRUD operations
- **[Golden Path Flow](design/03-golden-path-flow.md)** - Primary 5-step user workflow
- **[UI States & Errors](design/04-ui-states-errors.md)** - Status states and error patterns
- **[Figma Screens Checklist](design/05-figma-screens-checklist.md)** - 8-10 core screens for MVP
- **[Component Library](design/06-component-library.md)** - Reusable component requirements
- **[MVP UX Rules](design/07-mvp-ux-rules.md)** - Design constraints and simplicity guidelines

### Interactive Swagger Documentation

Interactive API documentation is available in the `docs/` directory:

- **[Edge API Documentation](docs/edge-api-docs.html)** - Interactive API documentation for Edge API
- **[Backend API Documentation](docs/backend-api-docs.html)** - Interactive API documentation for Backend API

These HTML files use Swagger UI to provide an interactive interface for exploring the APIs, including:
- Browse all endpoints
- View request/response schemas
- Test API calls (when connected to a running server)
- Download the OpenAPI specification

### Viewing Documentation Locally

1. **Using the provided Python server** (recommended):
   ```bash
   # Make sure virtual environment is activated
   source venv/bin/activate  # On macOS/Linux
   
   # Run the documentation server
   python serve-docs.py
   
   # Or directly:
   ./serve-docs.py
   
   # Then open in browser:
   # http://localhost:8000/ - Home page with README and quick links
   # http://localhost:8000/docs/edge-api-docs.html - Edge API Swagger
   # http://localhost:8000/docs/backend-api-docs.html - Backend API Swagger
   ```

2. **Using Python's built-in HTTP server**:
   ```bash
   python3 -m http.server 8000
   
   # Then open in browser:
   # http://localhost:8000/docs/edge-api-docs.html
   # http://localhost:8000/docs/backend-api-docs.html
   ```

3. **Using Node.js** (if you have it installed):
   ```bash
   npx http-server -p 8000
   ```

4. **Direct file opening**:
   - Simply open the HTML files directly in your browser (some features may be limited due to CORS)

### Online Swagger Editor

You can also view and edit the specifications using the [Swagger Editor](https://editor.swagger.io/):
1. Copy the contents of `edge-api-spec.yaml` or `backend-api-spec.yaml`
2. Paste into https://editor.swagger.io/
3. View the interactive documentation

## UI/UX Design Documentation

Comprehensive design documentation for the MVP UI/UX is available in the [`design/`](design/) directory. These documents should be provided to UI/UX designers along with the API specifications.

**Key Documents**:
- **[Design Documentation Overview](design/README.md)** - Complete overview and navigation
- **[MVP Information Architecture](design/01-mvp-information-architecture.md)** - Navigation structure and hierarchy
- **[Data Objects (UI-level)](design/02-data-objects-ui-level.md)** - First-class UI entities
- **[Golden Path Flow](design/03-golden-path-flow.md)** - Primary 5-step user workflow
- **[UI States & Errors](design/04-ui-states-errors.md)** - Status states and error patterns
- **[Figma Screens Checklist](design/05-figma-screens-checklist.md)** - 8-10 core screens for MVP
- **[Component Library](design/06-component-library.md)** - Reusable component requirements
- **[MVP UX Rules](design/07-mvp-ux-rules.md)** - Design constraints and simplicity guidelines

## File Structure

```
detroit-aero-specs/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── serve-docs.py             # Python script to serve documentation
├── .gitignore                # Git ignore file
├── edge-api-spec.yaml        # Edge API OpenAPI 3.1.0 specification
├── backend-api-spec.yaml     # Backend API OpenAPI 3.1.0 specification
├── venv/                     # Python virtual environment (not in git)
├── docs/
│   ├── edge-api-docs.html    # Interactive Swagger UI for Edge API
│   └── backend-api-docs.html # Interactive Swagger UI for Backend API
└── design/
    ├── README.md             # Design documentation overview
    ├── 01-mvp-information-architecture.md
    ├── 02-data-objects-ui-level.md
    ├── 03-golden-path-flow.md
    ├── 04-ui-states-errors.md
    ├── 05-figma-screens-checklist.md
    ├── 06-component-library.md
    └── 07-mvp-ux-rules.md
```

## Specification Format

Both specifications are written in **OpenAPI 3.1.0** format using JSON syntax (despite the `.yaml` extension). The specifications include:

- Complete API endpoint definitions
- Request/response schemas
- Authentication requirements
- Error responses
- Example values and descriptions

## Version

Current API version: **0.2.0**

### What's New in v2

v2 introduces significant enhancements for fleet management, edge task planning, and agent orchestration:

- **Fleet/Asset Management**: Register and manage drones/robots as assets
- **Edge Task Planning**: Configure per-asset tasks with model bindings
- **Agent Plan Templates**: Reusable backend processing pipelines
- **Dispatch from Mission**: Convenient endpoint to create dispatches from missions
- **Model Registry**: Approved models for mission configuration

See [V2_API_CHANGES.md](V2_API_CHANGES.md) for complete details.

## API Examples

### v2 Example: Create Mission with Assets and Edge Tasks

```json
POST /missions
{
  "mission_name": "First Responder - Factory Fire",
  "location": { "lat": 42.3314, "lon": -83.0458 },
  "time_range": {
    "from": "2026-02-03T14:00:00Z",
    "to": "2026-02-03T18:00:00Z"
  },
  "assets": [
    {
      "asset_id": "drone-001",
      "edge_host": "192.168.1.10",
      "role": "visual_overwatch",
      "required_payload_types": ["video"],
      "streams": ["rgb-front-rtsp"]
    },
    {
      "asset_id": "drone-002",
      "edge_host": "192.168.1.11",
      "role": "hazard_detection",
      "required_payload_types": ["gas_sensor", "thermal"],
      "streams": ["thermal-rtsp", "gas-telemetry"]
    }
  ],
  "edge_task_plan": [
    {
      "asset_id": "drone-001",
      "tasks": [
        {
          "task_id": "task-human-detect",
          "task_type": "object_detection",
          "streams": ["rgb-front-rtsp"],
          "model_ref": { "model_id": "yolo-human-v3" },
          "params": { "conf_threshold": 0.35, "emit_events": true }
        }
      ]
    },
    {
      "asset_id": "drone-002",
      "tasks": [
        {
          "task_id": "task-smoke-detect",
          "task_type": "object_detection",
          "streams": ["thermal-rtsp"],
          "model_ref": { "model_id": "yolo-smoke-v2" },
          "params": { "conf_threshold": 0.4, "emit_events": true }
        },
        {
          "task_id": "task-gas-alert",
          "task_type": "sensor_threshold",
          "streams": ["gas-telemetry"],
          "params": { "threshold_ppm": 35, "emit_events": true }
        }
      ]
    }
  ],
  "model_policy": {
    "allowed_sources": ["platform_registry", "approved_by_admin"],
    "require_model_hash": true
  },
  "reporting_expectations": {
    "site_report_type": "first_responder",
    "include": ["photos", "maps", "metrics", "detections_summary"]
  },
  "agent_plan_template_id": "agent-plan-first-responder-v1"
}
```

### v2 Example: Create Dispatch from Mission

```json
POST /missions/{mission_id}/dispatches
{
  "dispatch_name": "First Responder - Run #1",
  "run_immediately": true
}
```

### v2 Example: Register Asset

```json
POST /fleet/assets
{
  "name": "DJI Mavic 3 - Fire Response Unit",
  "type": "drone",
  "edge_host": "192.168.1.10",
  "edge_jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### v2 Example: Apply Edge Plan

```json
POST /jobs/{job_id}/edge-plan/apply
{
  "tasks": [
    {
      "task_id": "task-human-detect",
      "task_type": "object_detection",
      "streams": ["rgb-front-rtsp"],
      "model_ref": { "model_id": "yolo-human-v3" },
      "params": { "conf_threshold": 0.35, "emit_events": true }
    }
  ]
}
```

## Contributing

When updating the API specifications:

1. Make changes to the appropriate spec file (`edge-api-spec.yaml` or `backend-api-spec.yaml`)
2. Validate the specification using [Swagger Editor](https://editor.swagger.io/) or [OpenAPI Validator](https://apitools.dev/swagger-parser/)
3. Test the interactive documentation by opening the HTML files
4. Update design documentation if UI flows change
5. Commit and push changes

## Tools & Resources

- [OpenAPI Specification](https://swagger.io/specification/)
- [Swagger UI](https://swagger.io/tools/swagger-ui/)
- [Swagger Editor](https://editor.swagger.io/)
- [OpenAPI Generator](https://openapi-generator.tech/) - Generate client SDKs and server stubs

## License

[Add your license information here]
