# MVP Information Architecture + Navigation

## Primary Navigation

The MVP should include the following **primary navigation items**:

1. **Fleet** - Manage drones and edge devices
2. **Missions** - Create and manage missions
3. **Dispatch** - Agentic pipeline control and monitoring
4. **Reports** - View dispatch and agent reports
5. **Compliance** - View compliance posture (edge + backend)
6. **Settings** - System configuration and preferences

## Secondary Navigation

### Models Management (Optional)

**Option A: Hidden behind "Edge details"** (Recommended for MVP)
- Models are accessed via Fleet → Edge Device Detail → Models tab
- Keeps the primary nav clean and focused
- Models are edge-specific, so this makes logical sense

**Option B: Secondary nav item "Models"**
- Only include if model management needs to be a first-class feature
- Adds complexity to navigation
- Consider for post-MVP if model management becomes critical

## Design Goal

**Keep it simple. Avoid over-designing.**

The MVP should focus on the core workflow: Fleet → Missions → Dispatch → Reports. Everything else should be secondary or hidden until needed.

## Navigation Hierarchy

```
Primary Nav
├── Fleet
│   ├── Fleet List (default)
│   └── Edge Device Detail
│       ├── Overview tab
│       ├── Payloads tab
│       ├── Models tab
│       └── Health tab
├── Missions
│   ├── Missions List (default)
│   ├── Mission Create/Edit
│   └── Mission Detail
├── Dispatch
│   ├── Dispatch Builder (Create)
│   └── Dispatch Monitor (Detail)
├── Reports
│   ├── Dispatch Report Viewer
│   └── Agent Report Detail
├── Compliance
│   └── Compliance Dashboard
└── Settings
    └── System Settings
```

## Breadcrumb Strategy

Use breadcrumbs for deep navigation:
- `Fleet > Edge Device: edge-001 > Models`
- `Missions > Mission: Site Survey 2024 > Dispatch: Analysis Pipeline`
- `Reports > Dispatch: Analysis Pipeline > Agent: site-report-agent`
