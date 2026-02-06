# Golden Path Flow (5 Steps)

This document defines the **primary user workflow** that maps directly to the API endpoints. This prevents the designer from inventing flows that don't align with the backend implementation.

## Golden Path: Mission Setup to Report Viewing

```
┌─────────────────────────────────────────────────────────────────┐
│                    GOLDEN PATH WORKFLOW                         │
└─────────────────────────────────────────────────────────────────┘

Step 1: Register Asset / Add Edge Device
├── User Action: Register asset with host/IP + JWT token, or add edge device
├── UI: Fleet → "Register Asset" or "Add Edge Device" form
├── API Calls:
│   ├── POST /fleet/assets (Backend API) - Register new asset
│   │   └── Body: { name, type, edge_host, edge_jwt }
│   └── (Legacy: Store edge credentials locally)
└── Result: Asset registered in fleet

Step 2: Discover Specs (Auto or Manual)
├── User Action: Click "Fetch Specs" or auto-fetch on registration
├── UI: Fleet → Asset Detail → Overview tab
├── API Calls:
│   ├── GET /fleet/assets/{asset_id} (Backend API) - Get asset details
│   ├── GET /specs (Edge API) - Get edge specs
│   └── GET /payloads (Edge API) - Get payload specs
└── Result: Display asset info, drone model, payloads, edge capabilities

Step 3: Create Mission + Assign Assets + Configure Edge Tasks
├── User Action: Create mission with name, location, time range, assign assets, configure edge tasks
├── UI: Missions → "Create Mission" form
├── API Calls:
│   ├── GET /fleet/assets (Backend API) - List available assets
│   ├── GET /model-registry (Backend API) - List approved models
│   ├── POST /missions (Backend API)
│   │   └── Body: { 
│   │       mission_name, location, time_range,
│   │       assets: [{ asset_id, edge_host, role, required_payload_types, streams }],
│   │       edge_task_plan: [{ asset_id, tasks: [{ task_id, task_type, streams, model_ref, params }] }],
│   │       agent_plan_template_id,
│   │       model_policy, reporting_expectations
│   │     }
│   └── (Legacy: POST /missions/{mission_id}/edges - deprecated, use assets instead)
└── Result: Mission created with assets assigned and edge tasks configured

Step 4: Create Dispatch + Start (or Dispatch from Mission)
├── User Action: Create dispatch from mission (uses agent plan template) OR build custom dispatch
├── UI: Missions → Mission Detail → "Create Dispatch" OR Dispatch → "Create Dispatch" builder
├── API Calls (Option A - Dispatch from Mission):
│   ├── POST /missions/{mission_id}/dispatches (Backend API)
│   │   └── Body: { dispatch_name, agent_plan_template_id (optional override), run_immediately }
│   └── (If run_immediately=false) POST /dispatches/{dispatch_id}/start
├── API Calls (Option B - Custom Dispatch):
│   ├── GET /agent-plan-templates (Backend API) - List available templates
│   ├── POST /dispatches (Backend API)
│   │   └── Body: { mission_id, dispatch_name, agent_plan[] OR agent_plan_template_id, run_immediately }
│   └── (If run_immediately=false) POST /dispatches/{dispatch_id}/start
└── Result: Dispatch running, agent instances executing

Step 5: View Reports
├── User Action: Navigate to dispatch report
├── UI: Reports → Dispatch Report viewer
├── API Calls:
│   ├── GET /dispatches/{dispatch_id}/report (Backend API)
│   ├── GET /dispatches/{dispatch_id}/agents (Backend API)
│   └── GET /agents/{agent_instance_id}/report (Backend API)
│       └── (for each agent instance)
└── Result: Display summary, artifacts, agent reports
```

## Detailed Flow Diagram

```
┌─────────────┐
│   FLEET     │
│             │
│ Add Edge    │───┐
│ Device      │   │
└─────────────┘   │
                  │
                  ▼
         ┌────────────────┐
         │  Discover      │
         │  Specs         │
         │                │
         │ GET /specs     │
         │ GET /payloads  │
         └────────────────┘
                  │
                  ▼
         ┌────────────────┐
         │   MISSIONS     │
         │                │
         │ Create Mission │───┐
         │ (with assets,  │   │
         │  edge tasks,   │   │
         │  agent plan)   │   │
         │                │   │
         │ POST /missions │   │
         │ (includes      │   │
         │  assets[],     │   │
         │  edge_task_    │   │
         │  plan[],       │   │
         │  agent_plan_   │   │
         │  template_id)  │   │
         └────────────────┘   │
                  │             │
                  ▼             │
         ┌────────────────┐     │
         │   DISPATCH      │     │
         │                │     │
         │ Create from    │     │
         │ Mission OR     │     │
         │ Custom Build   │     │
         │                │     │
         │ POST /missions │     │
         │    /{id}/      │     │
         │    dispatches  │     │
         │ OR             │     │
         │ POST /dispatches│    │
         └────────────────┘     │
                  │             │
                  ▼             │
         ┌────────────────┐     │
         │ Start Dispatch │     │
         │ (or auto-start │     │
         │  if run_       │     │
         │  immediately)   │     │
         │                │     │
         │ POST /dispatches│    │
         │    /{id}/start  │    │
         └────────────────┘     │
                  │             │
                  ▼             │
         ┌────────────────┐     │
         │    REPORTS     │     │
         │                │     │
         │ View Reports   │     │
         │                │     │
         │ GET /dispatches│     │
         │    /{id}/report│     │
         │ GET /agents/   │     │
         │    {id}/report │     │
         └────────────────┘     │
                  │             │
                  └─────────────┘
```

## Alternative Flows

### Quick Start (Minimal Setup)
1. Add Edge Device (with auto-spec discovery)
2. Create Mission (with edge auto-attach)
3. Create & Start Dispatch (single action)
4. View Reports

### Multi-Asset Mission (v2)
1. Register multiple Assets (drones/robots)
2. Create Mission with multiple assets assigned
3. Configure edge tasks per asset (different models/tasks per asset)
4. Create Dispatch from Mission (uses agent plan template)
5. View aggregated reports

### Legacy Multi-Edge Mission (v1 - deprecated)
1. Add multiple Edge Devices
2. Create Mission
3. Attach multiple edges to mission (legacy endpoint)
4. Create Dispatch (runs across all edges)
5. View aggregated reports

## Error Handling in Flow

At each step, handle these errors:
- **Step 2**: Edge unreachable → Show "Connection failed", allow retry
- **Step 3**: Invalid mission data → Show validation errors
- **Step 4**: Dispatch creation fails → Show error, allow edit
- **Step 5**: Report not ready → Show "Generating..." state

## Design Requirements

1. **Each step should have clear visual feedback** (loading states, success/error messages)
2. **Allow users to go back** and edit previous steps
3. **Show progress indicators** for multi-step processes
4. **Enable "Save as Draft"** for missions and dispatches before starting
5. **Provide shortcuts** to jump between related objects (Mission → Dispatches → Reports)
