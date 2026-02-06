# Figma Screens Checklist (MVP Minimum)

This document lists the **8-10 core screens** needed for the MVP. Building only these screens will result in a clean, focused MVP without bloat.

## Screen Inventory

### 0. Authentication (2 screens)

#### 0.1 Login
**Purpose**: User authentication and JWT token entry

**Elements**:
- Email/Username input
- Password input (or JWT token input field)
- "Remember me" checkbox (optional)
- "Log in" button
- Error message area (for "Token expired / invalid" messages)
- "Forgot password?" link (if applicable)

**States**:
- Default (empty form)
- Loading (submitting)
- Error (invalid credentials)
- Success (redirecting)

**API Notes**:
- Handles 401 errors with "Session expired" message
- Redirects to appropriate page after login

---

#### 0.2 Org / Workspace Selector (Optional for MVP)
**Purpose**: Select organization/workspace (can be single-org for MVP)

**Elements**:
- List of organizations/workspaces
- "Select" button for each org
- "Skip" or "Use Default" option (if single-org mode)

**MVP Decision**: Can be skipped if single-org deployment

---

### 1. Fleet / Assets (v2) (2-3 screens)

#### 1.1 Fleet / Assets List (v2)
**Purpose**: View all registered assets (drones/robots) in the fleet

**Table Columns**:
- Asset name
- Type (drone/robot/other)
- Edge host (IP/hostname)
- Online status (badge: online/offline)
- Payload types (comma-separated)
- Last seen (timestamp)
- Actions (view, edit, remove)

**Actions**:
- **Primary CTA**: "Register Asset" button (top right)
- Row click → Navigate to Asset Detail
- Filter by:
  - Type (drone/robot/other)
  - Online status
  - Payload type
- Sort by name, type, last seen

**Empty State**:
- "No assets registered" message
- "Register Asset" CTA
- Link to "Learn about asset registration"

**API Endpoints**:
- Backend API: `GET /fleet/assets` (with optional filters)

---

#### 1.2 Asset Registration (v2)
**Purpose**: Register a new asset (drone/robot) in the fleet

**Form Fields**:
- Asset name (required, text input)
- Type (required, dropdown: drone/robot/other)
- Edge host (required, text input - IP or hostname)
- Edge JWT (required, text input with show/hide toggle)
- "Validate connection" toggle (tests edge connectivity before save)

**Actions**:
- "Register" button (creates asset, POST /fleet/assets)
- "Cancel" button (navigates back)
- "Test Connection" button (validates edge host and JWT)

**API Endpoints**:
- Backend API: `POST /fleet/assets`
- Edge API: `GET /health` (for connection test)

**Validation**:
- Asset name: Required, max length
- Type: Required
- Edge host: Required, valid IP/hostname format
- Edge JWT: Required, valid JWT format

---

#### 1.3 Asset Detail (v2)
**Purpose**: View asset details, specs, and status

**Overview Section**:
- Asset name, type badge
- Edge host, edge_id
- Online/offline status indicator
- Registered at timestamp
- Last seen timestamp

**Specs Section** (auto-populated from edge):
- Drone specs (manufacturer, model, serial, firmware, type)
- Payloads list:
  - Payload ID, type, name
  - Streams (stream_id, protocol, resolution, fps)
- Compute specs (platform, CPU, GPU, RAM, storage)
- Connectivity specs (interfaces, IP)

**Actions**:
- "Refresh Specs" button (re-fetches from edge)
- "Edit Asset" button (update name, host, JWT)
- "Remove Asset" button (with confirmation)
- "View in Mission" link (if asset is assigned to missions)

**API Endpoints**:
- Backend API: `GET /fleet/assets/{id}`
- Edge API: `GET /specs`, `GET /payloads` (for refresh)

---

#### 1.4 Legacy Fleet List (v1 - deprecated, optional)
**Purpose**: View all registered edge devices (legacy view, shown only if legacy edges exist)

**Table Columns**:
- Edge ID
- Host/IP
- Drone model (from `/specs`)
- Last seen (timestamp)
- Payload count (from `/payloads`)
- Status (online/offline indicator)

**Actions**:
- **Primary CTA**: "Add Edge Device" button (top right)
- Row click → Navigate to Edge Device Detail
- "Refresh" button (re-fetch all specs)

**Empty State**:
- "No edge devices" message
- "Add Edge Device" CTA

**API Endpoints**:
- Edge API: `/specs`, `/payloads` (per device)
- Backend API: None (edge devices stored locally or in backend config)

---

#### 1.2 Edge Device Detail
**Purpose**: View detailed edge device information

**Tabs**:
1. **Overview**
   - Edge ID, Host/IP
   - Drone specs (manufacturer, model, serial, firmware)
   - Compute specs (platform, CPU, GPU, RAM, storage)
   - Connectivity info
   - Last seen timestamp
   - Health status

2. **Payloads**
   - Table: Payload ID, Type, Name, Streams count
   - Expandable rows showing stream details (stream_id, protocol, resolution, fps)

3. **Models**
   - Table: Model ID, Name, Version, Task, Framework, Status (active/inactive)
   - Actions: "Upload Model", "Delete Model" (if allowed)

4. **Health**
   - Health check status
   - Uptime
   - System metrics (if available)

**Actions**:
- "Fetch latest specs" button (calls `/specs` and `/payloads`)
- "Open Edge Swagger" link (optional, opens edge-api-docs.html)
- "Edit Edge" button (update host/JWT)
- "Remove Edge" button (with confirmation)

**API Endpoints**:
- Edge API: `/specs`, `/payloads`, `/models`, `/health`

---

### 2. Missions (3 screens)

#### 2.1 Missions List
**Purpose**: View all missions

**Table Columns**:
- Mission name
- Location (lat/lon or address)
- Time range (from - to)
- Status (badge: planned/active/stopped/archived)
- # Edges (count of attached edges)
- Last updated (timestamp)

**Actions**:
- **Primary CTA**: "Create Mission" button (top right)
- Row click → Navigate to Mission Detail
- Filter by status (planned/active/stopped/archived)
- Sort by date, name, status

**Empty State**:
- "No missions" message
- "Create Mission" CTA

**API Endpoints**:
- Backend API: `GET /missions` (with optional status filter)

---

#### 2.2 Mission Create / Edit (v2)
**Purpose**: Create or edit a mission with asset assignment and edge task configuration

**Form Fields**:
- Mission name (required, text input)
- Location:
  - Latitude (required, number input)
  - Longitude (required, number input)
  - Altitude (optional, number input, meters)
  - Address (optional, text input)
- Time range:
  - From (required, datetime picker)
  - To (required, datetime picker)
- Metadata (optional, JSON editor or key-value pairs)

**Asset Assignment Section** (v2):
- Multi-select dropdown: Available assets from fleet (GET /fleet/assets)
- Filter by payload types (e.g., "needs thermal", "needs gas sensor")
- List of selected assets with:
  - Asset name, type, edge host
  - Online status indicator
  - Remove button
- "Register New Asset" link (opens asset registration modal)

**Edge Task Configuration Section** (v2):
- For each selected asset:
  - Asset name header
  - Task list (expandable)
  - "Add Task" button
  - For each task:
    - Task ID (auto-generated or manual)
    - Task type dropdown (object_detection, classification, tracking, sensor_threshold)
    - Stream selection (multi-select from asset's available streams)
    - Model selection (dropdown filtered by task type and compatible payload types)
      - Shows: model name, version, description
      - Source: GET /model-registry
    - Parameters (collapsible):
      - Confidence threshold (for detection tasks)
      - IOU threshold (for detection tasks)
      - Emit events toggle
      - Other task-specific params
    - Remove task button

**Agent Plan Template Section** (v2):
- Dropdown: Select agent plan template (GET /agent-plan-templates)
- Filter by mission type
- Shows template name, version, description
- "View Template Details" link (shows agent plan preview)
- "Advanced: Edit Plan" (collapsed, allows custom agent plan override)

**Model Policy Section** (v2):
- Allowed sources checkboxes:
  - Platform registry
  - Approved by admin
  - Tenant uploaded
- "Require model hash" toggle
- Max model size (optional, MB)

**Reporting Expectations Section** (v2):
- Site report type dropdown (first_responder, infrastructure, environmental, etc.)
- Include checkboxes:
  - Photos
  - Maps
  - Metrics
  - Detections summary
  - Videos
  - Logs

**Legacy Edge Attachment Section** (deprecated, hidden by default):
- Multi-select dropdown: Available edge devices
- "Validate connection" toggle
- List of selected edges with remove button
- Note: "This section is deprecated. Use Asset Assignment instead."

**Actions**:
- "Save" button (creates/updates mission)
- "Cancel" button (navigates back)
- "Save as Draft" button (saves without validation)

**API Endpoints**:
- Backend API: `GET /fleet/assets` (list assets)
- Backend API: `GET /model-registry` (list approved models)
- Backend API: `GET /agent-plan-templates` (list templates)
- Backend API: `POST /missions` (create with assets, edge_task_plan, agent_plan_template_id)
- Backend API: `PATCH /missions/{id}` (update)
- Backend API: `POST /missions/{id}/edges` (legacy, deprecated)

**Validation**:
- Mission name: Required, max length
- Location: Lat/lon required, valid ranges
- Time range: From < To
- At least one asset must be selected
- Each asset must have at least one task (or allow empty for manual configuration later)
- Each task must have valid model reference
- Model must be compatible with selected streams

---

#### 2.3 Mission Detail
**Purpose**: View mission details and manage mission lifecycle

**Overview Section**:
- Mission name, status badge
- Location (lat/lon, address)
- Time range
- Created at timestamp
- Agent plan template name (if assigned) - v2

**Assigned Assets Section** (v2):
- List of assigned assets:
  - Asset name, type, edge host
  - Online/offline status indicator
  - Payload types
  - Link to asset detail
- "Assign Assets" button (if no assets assigned)

**Edge Tasks Section** (v2):
- Expandable list per asset:
  - Asset name header
  - Task count badge
  - Expand to show:
    - Task ID, type, model, streams
    - Task status (if mission active)
    - Parameters summary

**Legacy Edges Section** (deprecated, shown only if present):
- List of attached edges (with status indicators)
- Note: "Legacy edge attachment. Consider migrating to Asset Assignment."

**Actions**:
- "Start Mission" button (if status = planned)
- "Stop Mission" button (if status = active)
- "Edit Mission" button (navigate to edit form)
- "Create Dispatch" button (v2 - convenience action) - opens dispatch creation from mission
- "Archive Mission" button (if status = stopped)

**Ingestion Log Section** (Optional):
- Table: Timestamp, Asset ID/Edge ID, Ingest ID, Status
- Shows recent `POST /missions/{id}/data` responses
- "View all" link to full log

**Related Dispatches Section**:
- List of dispatches for this mission
- Link to each dispatch detail
- "Create New Dispatch" button (v2)

**API Endpoints**:
- Backend API: `GET /missions/{id}`
- Backend API: `POST /missions/{id}/start`
- Backend API: `POST /missions/{id}/stop`
- Backend API: `POST /missions/{id}/dispatches` (v2 - create dispatch from mission)

---

### 3. Dispatch (2 screens)

#### 3.1 Dispatch Builder (Create Dispatch) - v2
**Purpose**: Create a dispatch with agent plan configuration (from template or custom)

**Form Fields**:
- Dispatch name (required, text input)
- Mission selection (dropdown, pre-filled if coming from mission detail)
- **Agent Plan Source** (v2):
  - Radio buttons:
    - "Use Agent Plan Template" (default if mission has template_id)
    - "Custom Agent Plan"
  - If "Use Template":
    - Template dropdown (GET /agent-plan-templates)
    - Template preview (read-only, shows agent plan)
    - "Override Template" toggle (allows custom modifications)
  - If "Custom" or "Override":
    - Agent plan builder:
      - Add agent type (dropdown: ingestion-agent, metadata-agent, ai-inference-agent, reporting-agent, notifications-agent, compliance-agent, etc.)
      - Agent config (JSON editor, collapsible)
      - Dependencies (optional, multi-select from other agents in plan)
- **Run Options** (v2):
  - "Run immediately" toggle (default: false)
  - If false, dispatch is created in "created" status
  - If true, dispatch is created and started automatically
  - Reorder agents (drag-and-drop or up/down arrows)
  - Remove agent button
  - Dependencies (optional, multi-select: depends on which agents)

**Inputs Section**:
- "Use latest mission data" checkbox (default: checked)
- Artifact filters (optional, multi-select or text input)

**Metadata** (optional):
- JSON editor for additional metadata

**Actions**:
- "Create Dispatch" button (creates but doesn't start)
- "Create & Start" button (creates and immediately starts)
- "Cancel" button

**API Endpoints**:
- Backend API: `POST /dispatches`

**Design Notes**:
- Agent config accepts raw JSON (don't build fancy config UIs yet)
- Show agent type descriptions on hover
- Validate JSON before submission

---

#### 3.2 Dispatch Monitor (Detail)
**Purpose**: Monitor dispatch execution and control agent pipeline

**Header Section**:
- Dispatch name, status badge
- Mission link
- Created/started/stopped timestamps

**Actions**:
- "Start Dispatch" button (if status = created)
- "Stop Dispatch" button (if status = running)
- "Retry" button (if status = failed)

**Agent Instances Table**:
- Columns: Agent Type, Status, Started At, Ended At, Actions
- Status badges: queued/running/succeeded/failed/canceled
- Click row → Navigate to Agent Report

**Live Status Indicators**:
- Overall dispatch status (with auto-refresh if running)
- Agent instance status updates (polling or websocket)

**Summary Section**:
- Dispatch summary (if available)
- Quick metrics (if available)

**API Endpoints**:
- Backend API: `GET /dispatches/{id}`
- Backend API: `POST /dispatches/{id}/start`
- Backend API: `POST /dispatches/{id}/stop`
- Backend API: `GET /dispatches/{id}/agents`

---

### 4. Reports (1 screen)

#### 4.1 Reports Viewer
**Purpose**: View dispatch and agent reports

**Dispatch Report View** (default):
- Dispatch summary (text)
- Outputs section:
  - Artifact list component (type, name, uri, download/open buttons)
- Agent instances summary:
  - Table: Agent Type, Status, Report Link
  - Click → Navigate to Agent Report Detail
- Metrics section (if available):
  - JSON viewer component (collapsible tree)

**Agent Report Detail View** (drill-down):
- Agent instance ID, type, status
- Summary (text)
- Outputs section:
  - Artifact list component
- Logs section:
  - Collapsible log viewer
- Metrics section:
  - JSON viewer component

**Actions**:
- "Export Report" button (download as JSON/PDF)
- "Download Artifact" buttons (per artifact)
- "Back to Dispatch" link

**API Endpoints**:
- Backend API: `GET /dispatches/{id}/report`
- Backend API: `GET /agents/{agent_instance_id}/report`

**Navigation**:
- Can be accessed from:
  - Dispatch Monitor → "View Report" button
  - Agent Instances table → Click agent row

---

### 5. Compliance (1 screen)

#### 5.1 Compliance Dashboard
**Purpose**: View compliance posture for edge and backend

**Layout**: Two main cards/sections

**Edge Compliance Card**:
- Title: "Edge Device Compliance"
- Fields:
  - FAA: Part 107 Ready, COA Supported, BVLOS Supported, Remote ID
  - BlueUAS: NDAA Compliant, BlueUAS Requirements Met, Listed on DIU BlueUAS
  - Data Governance: At Rest Encryption, In Transit TLS, PII Handling
- Per-edge breakdown (if multiple edges)

**Backend Compliance Card**:
- Title: "Backend Compliance"
- Fields:
  - Security: JWT Required, TLS Required, Audit Logging
  - Retention: Default Days, Legal Hold Supported
  - FAA/BlueUAS: Stores Edge Attestations, Supports Evidence Bundle

**Visual Indicators**:
- Green checkmark: Compliant
- Yellow warning: Partial compliance
- Red X: Non-compliant
- Gray dash: Unknown/Not applicable

**Actions**:
- "Refresh" button (re-fetch compliance specs)
- "Export Compliance Report" button (optional)

**API Endpoints**:
- Edge API: `GET /compliance/specs` (per edge device)
- Backend API: `GET /compliance/specs`

**MVP Alternative**: Can be merged into Settings page if keeping it super tight

---

### 6. Settings (1 screen, optional)

#### 6.1 System Settings
**Purpose**: System configuration and preferences

**Sections**:
- API Configuration (if needed)
- User Preferences
- Compliance (if not separate page)
- About/Version info

**MVP Note**: Can be minimal or skipped entirely

---

## Screen Summary

**Total Screens: 10-11**

0. Authentication (2): Login, Org Selector (optional)
1. Fleet (2): Fleet List, Edge Device Detail
2. Missions (3): Missions List, Mission Create/Edit, Mission Detail
3. Dispatch (2): Dispatch Builder, Dispatch Monitor
4. Reports (1): Reports Viewer
5. Compliance (1): Compliance Dashboard
6. Settings (1): System Settings (optional)

## Design Priorities

1. **Focus on Golden Path**: Missions → Dispatch → Reports
2. **One primary CTA per page**: Clear, prominent action button
3. **Consistent navigation**: Breadcrumbs, back buttons, clear hierarchy
4. **Mobile-responsive**: Should work on tablet/mobile (even if desktop-first)
5. **Accessibility**: WCAG 2.1 AA compliance (keyboard navigation, screen readers)

## Next Steps for Designer

1. Create wireframes for each screen
2. Design component library (see Component Library document)
3. Create user flow diagrams connecting screens
4. Design empty states, loading states, error states
5. Create design system (colors, typography, spacing)
