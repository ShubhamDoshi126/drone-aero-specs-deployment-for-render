# UI States & Errors

This document defines the **visual states and error patterns** that the UI must handle. These map directly to API response statuses and data fields.

## Status States

### Mission Status
**Source**: Backend API - `MissionResponse.status`

| Status | Visual Indicator | User Actions Available |
|--------|-----------------|----------------------|
| `planned` | Badge: Gray/Blue "Planned" | Edit, Start, Delete |
| `active` | Badge: Green "Active" | View, Stop |
| `stopped` | Badge: Yellow/Orange "Stopped" | View, Restart, Archive |
| `archived` | Badge: Gray "Archived" | View (read-only) |

**Design Notes**:
- Use consistent badge styling across all status displays
- Active missions should be visually prominent
- Archived missions should be visually de-emphasized (grayed out)

### Dispatch Status
**Source**: Backend API - `DispatchResponse.status`

| Status | Visual Indicator | User Actions Available |
|--------|-----------------|----------------------|
| `created` | Badge: Blue "Created" | Edit, Start, Delete |
| `running` | Badge: Green "Running" + Spinner | View, Stop |
| `stopped` | Badge: Yellow "Stopped" | View, Restart, Delete |
| `failed` | Badge: Red "Failed" | View, Retry, Delete |
| `completed` | Badge: Green "Completed" | View, Export, Delete |

**Design Notes**:
- Running state should show live updates (polling or websocket)
- Failed state should show error details on click
- Completed state should allow easy access to reports

### Detection Running Status
**Source**: Edge API - `DetectionStatus.running`

| Status | Visual Indicator | Location |
|--------|-----------------|----------|
| `true` | Badge: Green "Detecting" + Live indicator | Edge Device Detail, Mission Detail |
| `false` | Badge: Gray "Idle" | Edge Device Detail, Mission Detail |

**Design Notes**:
- Show detection status at edge device level
- Can be shown in mission detail if mission has active detection
- Use subtle animation for "live" detection indicator

### Agent Instance Status
**Source**: Backend API - `AgentInstance.status`

| Status | Visual Indicator | User Actions |
|--------|-----------------|--------------|
| `queued` | Badge: Gray "Queued" | View (read-only) |
| `running` | Badge: Blue "Running" + Spinner | View, Cancel |
| `succeeded` | Badge: Green "Succeeded" | View Report |
| `failed` | Badge: Red "Failed" | View Report, Retry |
| `canceled` | Badge: Gray "Canceled" | View (read-only) |

**Design Notes**:
- Show in agent instances table within dispatch monitor
- Click to view detailed agent report
- Failed agents should show error message on hover/click

## Error Patterns

### Authentication Errors

#### 401 Unauthorized
**API Response**: `401` status code

**UI Behavior**:
- Show toast notification: **"Authentication expired. Please log in again."**
- Redirect to login page
- Preserve current route for post-login redirect

**Design**:
- Toast: Red background, white text, auto-dismiss after 5 seconds
- Modal option: "Session Expired" modal with "Log In" button

#### 403 Forbidden
**API Response**: `403` status code

**UI Behavior**:
- Show toast notification: **"You don't have permission to perform this action."**
- Disable the action button/control
- Optionally show lock icon on restricted content

**Design**:
- Toast: Orange/Amber background
- Inline error: Show near the action that was attempted

### Conflict Errors

#### 409 Conflict
**API Response**: `409` status code with `ErrorResponse`

**Common Scenarios**:
- **Mission**: "A mission is already active" (if single-active policy)
- **Dispatch**: "Dispatch is already running"
- **Detection**: "Detection already running or conflicting job state"
- **Model**: "Model name/version already exists"

**UI Behavior**:
- Show inline error message: **"Already running / Conflicting state"**
- Show which conflicting resource exists
- Provide action: "View active mission" or "Stop current dispatch"

**Design**:
- Error message: Red text, clear and actionable
- Show context: "Cannot start mission because mission 'Site Survey' is already active"
- Action buttons: "View Active Mission" or "Stop and Continue"

### Not Found Errors

#### 404 Not Found
**API Response**: `404` status code with `ErrorResponse`

**Common Scenarios**:
- Mission not found
- Dispatch not found
- Edge device not found
- Agent instance not found

**UI Behavior**:
- Show error page or inline message: **"Not found"**
- Provide navigation back to list view
- Optionally suggest similar resources

**Design**:
- 404 page: Friendly message, "Back to Missions" button
- Inline: Show error banner at top of detail view
- Suggestion: "Did you mean...?" if similar names exist

### Validation Errors

#### 400 Bad Request
**API Response**: `400` status code with `ErrorResponse` containing validation details

**UI Behavior**:
- Show field-level validation errors
- Highlight invalid form fields
- Show summary of errors at top of form

**Design**:
- Red border on invalid input fields
- Error text below each field
- Error summary: "Please fix 3 errors below"

### Server Errors

#### 500 Internal Server Error
**API Response**: `500` status code

**UI Behavior**:
- Show toast notification: **"Server error. Please try again."**
- Log error for debugging
- Provide retry button

**Design**:
- Toast: Red background, "Retry" button
- Retry: Re-attempt the failed action

#### 502/503 Service Unavailable
**API Response**: `502` or `503` status code

**UI Behavior**:
- Show notification: **"Service temporarily unavailable. Retrying..."**
- Auto-retry with exponential backoff
- Show connection status indicator

**Design**:
- Status indicator: Red dot with "Offline" label
- Auto-retry: Show retry countdown
- Manual retry: "Retry Now" button

## Loading States

### API Call States

| State | Visual Indicator | Duration |
|-------|-----------------|----------|
| **Loading** | Spinner + "Loading..." text | Until response |
| **Success** | Checkmark icon + success message | 2-3 seconds |
| **Error** | Error icon + error message | Until dismissed |

### Long-Running Operations

**Operations that may take > 5 seconds**:
- Mission start/stop
- Dispatch start/stop
- Archive operations
- Spec discovery

**UI Behavior**:
- Show progress indicator (indeterminate spinner)
- Show estimated time if available
- Allow cancellation for start/stop operations
- Show "Processing..." state with cancel button

## State Transitions

### Mission State Machine
```
planned → active (via Start)
active → stopped (via Stop)
stopped → active (via Restart)
stopped → archived (via Archive)
archived → (read-only, no transitions)
```

### Dispatch State Machine
```
created → running (via Start)
running → stopped (via Stop)
running → failed (on error)
running → completed (on success)
stopped → running (via Restart)
failed → running (via Retry)
completed → (read-only, can delete)
```

## Design Requirements

1. **Consistent Status Badges**: Use same badge component for all status types
2. **Clear Error Messages**: Always show actionable error messages, not just codes
3. **Loading Feedback**: Never leave user wondering if action is processing
4. **Error Recovery**: Always provide a way to recover from errors (retry, go back, etc.)
5. **State Persistence**: Remember user's place when errors occur (don't lose form data)
