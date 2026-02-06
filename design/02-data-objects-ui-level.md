# Data Objects (UI-level)

This document defines the **first-class objects** that the UI will create, read, update, and delete (CRUD). These are the entities users will interact with directly, even though the underlying APIs may have broader capabilities.

## Data Objects Table

| Object | Key Fields | Parent/Child Relationships | API Endpoints |
|--------|-----------|---------------------------|---------------|
| **Asset** (v2) | - `asset_id`<br>- `name`<br>- `type` (drone/robot/other)<br>- `edge_host`<br>- `edge_id`<br>- `online` (status)<br>- `payload_types[]`<br>- `specs` (drone, payloads, compute) | Parent of: Payloads (via specs)<br>Associated with: Edge Device | Backend API: `/fleet/assets`, `/fleet/assets/{id}` |
| **Drone** (Fleet Item) | - `edge_id` (unique identifier)<br>- `drone.manufacturer`<br>- `drone.model`<br>- `drone.serial`<br>- `drone.firmware`<br>- `drone.type` | Parent of: Payloads<br>Associated with: Edge Device, Asset | Edge API: `/specs` |
| **Payload** | - `payload_id`<br>- `type` (video/audio/thermal/lidar/etc.)<br>- `name`<br>- `streams[]` (array of stream configs) | Child of: Drone, Asset | Edge API: `/payloads` |
| **Edge Device** | - `edge_id`<br>- `host` (IP or hostname)<br>- `edge_api_base` (optional explicit URL)<br>- `edge_jwt` (stored encrypted)<br>- Connectivity status (online/offline) | Parent of: Drone, Payloads, Models<br>Associated with: Asset | Backend API: `/missions/{id}/edges` (legacy)<br>Edge API: `/specs`, `/health` |
| **Mission** (v2) | - `mission_id`<br>- `mission_name`<br>- `location` (lat, lon, alt_m, address)<br>- `time_range` (from, to)<br>- `status` (planned/active/stopped/archived)<br>- `assets[]` (assigned assets - v2)<br>- `edge_task_plan[]` (per-asset tasks - v2)<br>- `agent_plan_template_id` (v2)<br>- `edges[]` (legacy - deprecated)<br>- `created_at` | Parent of: Dispatches<br>Associated with: Assets, Edge Devices | Backend API: `/missions`, `/missions/{id}`, `/missions/{id}/dispatches` (v2) |
| **Edge Task** (v2) | - `task_id`<br>- `task_type` (object_detection/classification/tracking/sensor_threshold)<br>- `streams[]`<br>- `model_ref` (model_id, version)<br>- `params` (conf_threshold, emit_events, etc.) | Child of: EdgeTaskPlan, Asset | Part of Mission's `edge_task_plan` |
| **Agent Plan Template** (v2) | - `template_id`<br>- `name`<br>- `version`<br>- `description`<br>- `mission_types[]`<br>- `agent_plan[]` (ordered agent configs)<br>- `created_at`, `updated_at` | Referenced by: Mission, Dispatch | Backend API: `/agent-plan-templates`, `/agent-plan-templates/{id}` |
| **Model** (v2) | - `model_id`<br>- `name`<br>- `version`<br>- `task` (detection/segmentation/classification/tracking)<br>- `compatible_payload_types[]`<br>- `description` | Referenced by: Edge Task | Backend API: `/model-registry`<br>Edge API: `/models` |
| **Dispatch** (v2) | - `dispatch_id`<br>- `mission_id`<br>- `dispatch_name`<br>- `status` (created/running/stopped/failed/completed)<br>- `agent_plan[]` (ordered agent configs)<br>- `agent_plan_template_id` (v2 - if from template)<br>- `created_at`, `started_at`, `stopped_at` | Child of: Mission<br>Parent of: Agent Instances, Reports | Backend API: `/dispatches`, `/missions/{id}/dispatches` (v2), `/dispatches/{id}/start`, `/dispatches/{id}/stop` |
| **Report** | - `report_id` (dispatch or agent instance ID)<br>- `summary` (text)<br>- `outputs[]` (artifact references)<br>- `agent_instances[]` (for dispatch reports)<br>- `metrics` (object) | Child of: Dispatch<br>Can be: Dispatch-level or Agent-level | Backend API: `/dispatches/{id}/report`, `/agents/{agent_instance_id}/report` |
| **Compliance Posture** | - Edge compliance specs (FAA, BlueUAS, NDAA)<br>- Backend compliance specs (security, retention, audit)<br>- Attestation status | Associated with: Edge Device, Backend System | Edge API: `/compliance/specs`<br>Backend API: `/compliance/specs` |

## Object Relationships

```
Asset (v2)
├── Edge Device (1:1)
│   ├── Drone (1:1)
│   │   └── Payloads (1:many)
│   ├── Models (1:many)
│   └── Health Status
└── Specs (drone, payloads, compute)

Mission (v2)
├── Assets (many:many) - v2
│   └── Edge Tasks (1:many per asset) - v2
│       └── Model Reference
├── Agent Plan Template (1:1 reference) - v2
├── Edge Devices (many:many) - legacy, deprecated
└── Dispatches (1:many)
    ├── Agent Instances (1:many)
    └── Reports (1:many)
        └── Artifacts (1:many)
```

## CRUD Operations by Object

### Asset (v2)
- **Create**: Register new asset (POST /fleet/assets)
- **Read**: View in Fleet list and detail (GET /fleet/assets, GET /fleet/assets/{id})
- **Update**: Update asset details, refresh specs
- **Delete**: Remove from fleet (optional)

### Drone
- **Read**: View in Fleet list and detail (via Asset or Edge Device)
- **Update**: Refresh specs from edge device
- **Delete**: N/A (managed by edge device)

### Payload
- **Read**: View in Edge Device detail → Payloads tab
- **Update**: N/A (read-only from edge)
- **Delete**: N/A

### Edge Device
- **Create**: Add new edge (host + JWT)
- **Read**: View in Fleet list and detail
- **Update**: Update host/JWT, validate connection
- **Delete**: Remove from fleet (optional)

### Mission (v2)
- **Create**: Create new mission with assets, edge tasks, agent plan template (POST /missions)
- **Read**: View in Missions list and detail (GET /missions, GET /missions/{id})
- **Update**: Edit mission details, assign/unassign assets, update edge tasks (PATCH /missions/{id})
- **Delete**: Archive mission (status change)

### Edge Task (v2)
- **Create**: Part of mission creation (included in edge_task_plan[])
- **Read**: View in Mission detail → Edge Tasks section
- **Update**: Edit as part of mission update
- **Delete**: Remove from mission's edge_task_plan

### Agent Plan Template (v2)
- **Create**: Create new template (admin-only, POST /agent-plan-templates)
- **Read**: View in Templates list and detail (GET /agent-plan-templates)
- **Update**: Update template (admin-only, PATCH /agent-plan-templates/{id})
- **Delete**: N/A (versioned, not deleted)

### Model (v2)
- **Read**: View in Model Registry (GET /model-registry)
- **Update/Delete**: N/A (managed by platform/admins)

### Dispatch
- **Create**: Build dispatch with agent plan
- **Read**: View in Dispatch monitor
- **Update**: Start/stop dispatch
- **Delete**: N/A (status-based lifecycle)

### Report
- **Read**: View dispatch and agent reports
- **Export**: Download artifacts
- **Update/Delete**: N/A (read-only)

### Compliance Posture
- **Read**: View in Compliance dashboard
- **Update/Delete**: N/A (read-only from APIs)

## Notes for Designer

- The UI should focus on these objects and their relationships
- Don't expose all API endpoints—only what's needed for these CRUD operations
- Use consistent patterns for list views, detail views, and create/edit forms across objects
- Consider how object relationships are visualized (e.g., Mission → Dispatches → Reports)
