# AeroPulse API v2 Changes

## Overview

This document outlines all API specification changes for v2, which introduces:
- **Fleet/Asset Management**: Assign drones/robots to missions
- **Edge Task Planning**: Per-asset task execution with model bindings
- **Agent Plan Templates**: Reusable backend processing pipelines
- **Dispatch from Mission**: Convenient endpoint to create dispatches from missions

---

## Backend API v2 Changes

### 1. New Endpoints

#### 1.1 Fleet/Assets Management
```
GET /fleet/assets
- List all assets (drones/robots) in the tenant's fleet
- Returns: asset_id, edge_host, payload_types, online status, specs

GET /fleet/assets/{asset_id}
- Get detailed asset information

POST /fleet/assets
- Register a new asset (admin-only)
```

#### 1.2 Agent Plan Templates
```
GET /agent-plan-templates
- List all available agent plan templates

GET /agent-plan-templates/{template_id}
- Get agent plan template details

POST /agent-plan-templates
- Create new agent plan template (admin-only)

PATCH /agent-plan-templates/{template_id}
- Update agent plan template (admin-only)
```

#### 1.3 Model Registry
```
GET /model-registry
- List approved models available for missions
- Returns: model_id, name, version, compatibility metadata
```

#### 1.4 Dispatch from Mission
```
POST /missions/{mission_id}/dispatches
- Create dispatch from mission (convenience endpoint)
- Uses mission's agent_plan_template_id by default
- Allows override of agent plan
```

---

### 2. Updated Mission Schema

#### 2.1 MissionCreateRequest (Extended)
```json
{
  "mission_name": "First Responder - Factory Fire",
  "location": { "lat": 42.3314, "lon": -83.0458 },
  "time_range": { "from": "2026-02-03T14:00:00Z", "to": "2026-02-03T18:00:00Z" },
  
  // NEW: Asset assignment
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
  
  // NEW: Edge task execution plan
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
  
  // NEW: Model policy
  "model_policy": {
    "allowed_sources": ["platform_registry", "approved_by_admin"],
    "require_model_hash": true
  },
  
  // NEW: Reporting expectations
  "reporting_expectations": {
    "site_report_type": "first_responder",
    "include": ["photos", "maps", "metrics", "detections_summary"]
  },
  
  // NEW: Agent plan template reference
  "agent_plan_template_id": "agent-plan-first-responder-v1",
  
  // EXISTING: Legacy edge attachment (deprecated, use assets instead)
  "edges": [...],
  
  // EXISTING: Other fields
  "policy": {...},
  "metadata": {...}
}
```

#### 2.2 New Schema Components

**MissionAsset**:
```json
{
  "asset_id": "string (required)",
  "edge_host": "string (required)",
  "role": "string (optional)",
  "required_payload_types": ["string"],
  "streams": ["string"]
}
```

**EdgeTaskPlan**:
```json
{
  "asset_id": "string (required)",
  "tasks": [
    {
      "task_id": "string (required)",
      "task_type": "string (enum: object_detection, classification, tracking, sensor_threshold, other)",
      "streams": ["string (required)"],
      "model_ref": {
        "model_id": "string (required)",
        "version": "string (optional)"
      },
      "params": {
        "conf_threshold": "number (optional)",
        "iou_threshold": "number (optional)",
        "emit_events": "boolean (optional)",
        "additionalProperties": true
      }
    }
  ]
}
```

**ModelPolicy**:
```json
{
  "allowed_sources": ["string (enum: platform_registry, approved_by_admin, tenant_uploaded)"],
  "require_model_hash": "boolean",
  "max_model_size_mb": "number (optional)"
}
```

**ReportingExpectations**:
```json
{
  "site_report_type": "string",
  "include": ["string (enum: photos, maps, metrics, detections_summary, videos, logs)"]
}
```

---

### 3. Updated Dispatch Schema

#### 3.1 DispatchCreateRequest (Enhanced)
```json
{
  "mission_id": "string (required)",
  "dispatch_name": "string (required)",
  
  // Enhanced: Agent plan (can be from template or custom)
  "agent_plan": [
    {
      "agent_type": "string (required)",
      "config": { "additionalProperties": true },
      "depends_on": ["string"]
    }
  ],
  
  // NEW: Agent plan template override
  "agent_plan_template_id": "string (optional)",
  
  // NEW: Run immediately option
  "run_immediately": "boolean (default: false)",
  
  // EXISTING: Other fields
  "inputs": {...},
  "metadata": {...}
}
```

#### 3.2 Dispatch from Mission Request
```json
{
  "dispatch_name": "string (required)",
  "agent_plan_template_id": "string (optional, overrides mission default)",
  "agent_plan": [
    {
      "agent_type": "string",
      "config": {...}
    }
  ],
  "run_immediately": "boolean (default: false)"
}
```

---

### 4. New Schema: AgentPlanTemplate

```json
{
  "template_id": "string",
  "name": "string",
  "version": "string",
  "description": "string",
  "mission_types": ["string"],
  "agent_plan": [
    {
      "agent_type": "string",
      "config": {...},
      "depends_on": ["string"]
    }
  ],
  "created_at": "date-time",
  "updated_at": "date-time",
  "created_by": "string"
}
```

---

### 5. New Schema: Asset

```json
{
  "asset_id": "string",
  "name": "string",
  "type": "string (enum: drone, robot, other)",
  "edge_host": "string",
  "edge_id": "string",
  "online": "boolean",
  "payload_types": ["string"],
  "specs": {
    "drone": {...},
    "payloads": [...],
    "compute": {...}
  },
  "registered_at": "date-time"
}
```

---

## Edge API v2 Changes

### 1. New Endpoint: Apply Edge Plan

```
POST /jobs/{job_id}/edge-plan/apply
- Apply a complete edge task plan for a job
- Accepts multiple tasks with model bindings per asset
- Returns status per task
```

**Request Body**:
```json
{
  "tasks": [
    {
      "task_id": "string (required)",
      "task_type": "string (required)",
      "streams": ["string (required)"],
      "model_ref": {
        "model_id": "string (required)",
        "version": "string (optional)"
      },
      "params": {
        "conf_threshold": "number",
        "emit_events": "boolean",
        "additionalProperties": true
      }
    }
  ]
}
```

**Response**:
```json
{
  "job_id": "string",
  "tasks": [
    {
      "task_id": "string",
      "status": "string (enum: accepted, running, failed)",
      "detection_id": "string (if started)",
      "error": "string (if failed)"
    }
  ]
}
```

---

### 2. Enhanced Detection Endpoints

#### 2.1 DetectionStartRequest (Enhanced)
- Support for multiple tasks per request
- Task grouping by asset/stream

#### 2.2 New: Task Status Endpoint
```
GET /detection/tasks/{task_id}
- Get status of a specific detection task
```

---

## Migration Notes

### Backward Compatibility
- Existing missions without `assets` or `edge_task_plan` will continue to work
- Legacy `edges` field is deprecated but still supported
- Backend will translate `assets` to `edges` for edge API calls if needed

### Recommended Migration Path
1. Phase 1: Add new fields as optional
2. Phase 2: UI encourages use of new fields
3. Phase 3: Deprecate legacy fields (with warnings)
4. Phase 4: Remove legacy fields (future version)

---

## Summary of Changes

### Backend API
- ✅ Extended `MissionCreateRequest` with assets, edge_task_plan, model_policy, reporting_expectations, agent_plan_template_id
- ✅ Added Fleet/Assets management endpoints
- ✅ Added Agent Plan Template CRUD endpoints
- ✅ Added Model Registry endpoint
- ✅ Added `POST /missions/{mission_id}/dispatches` convenience endpoint
- ✅ Enhanced `DispatchCreateRequest` with template support

### Edge API
- ✅ Added `POST /jobs/{job_id}/edge-plan/apply` endpoint
- ✅ Enhanced detection endpoints for multi-task support

---

## Next Steps

1. Review and approve these changes
2. Update `backend-api-spec.yaml` with v2 changes
3. Update `edge-api-spec.yaml` with v2 changes
4. Update design documentation to reflect new UI flows
5. Update README with v2 examples
