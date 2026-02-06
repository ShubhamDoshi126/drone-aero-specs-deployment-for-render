# MVP UX Rules

This document provides **explicit design constraints and rules** to keep the MVP simple and focused. Share these with your designer to prevent over-engineering.

## Core Principles

### 1. Everything Lives Under "Mission"

**Rule**: Missions are the primary organizing unit. Fleet exists to attach edges to missions. Reports exist under a dispatch/mission context.

**Implications**:
- Don't create standalone "Fleet Management" workflows
- Don't create standalone "Report Center" - reports are accessed via missions/dispatches
- Navigation should emphasize mission-centric flows
- Edge devices are primarily shown in context of missions

**Example Flow**:
```
Fleet → Add Edge → (immediately) → Attach to Mission
Mission → Create → Attach Edges → Create Dispatch → View Reports
```

**Avoid**:
- Complex fleet management features
- Standalone reporting dashboard
- Edge device management as primary workflow

---

### 2. One Primary CTA Per Page

**Rule**: Each page should have exactly one primary call-to-action button. All other actions are secondary.

**Primary CTAs by Page**:
- **Fleet List**: "Add Edge Device"
- **Missions List**: "Create Mission"
- **Mission Detail**: "Start Mission" (if planned) or "Stop Mission" (if active)
- **Dispatch Builder**: "Create Dispatch" or "Create & Start"
- **Dispatch Monitor**: "Start Dispatch" (if created) or "Stop Dispatch" (if running)
- **Reports**: "Export Report" or "Download Artifacts"

**Design Requirements**:
- Primary CTA: Prominent, colored button (usually top-right)
- Secondary actions: Outline buttons or icon buttons
- Destructive actions: Red button, with confirmation modal
- Disabled state: Show primary CTA but disabled if action not available

**Avoid**:
- Multiple competing primary actions
- Hidden or unclear primary actions
- Too many action buttons cluttering the interface

---

### 3. No Complex Map Tooling in MVP

**Rule**: Location = lat/lon + optional address string. No interactive maps, no drawing tools, no route planning.

**Location Input Design**:
- **Latitude**: Number input (-90 to 90)
- **Longitude**: Number input (-180 to 180)
- **Altitude**: Optional number input (meters)
- **Address**: Optional text input (freeform string)

**Visualization**:
- Show lat/lon as text: "40.7128°N, 74.0060°W"
- Show address if provided: "New York, NY"
- Optional: Static map image (via Google Maps Static API or similar) - **read-only, no interaction**

**Avoid**:
- Interactive map widgets
- Drawing polygons or routes
- Geocoding/search (can be added post-MVP)
- Map-based mission planning
- Real-time location tracking on map

**Post-MVP**:
- Interactive map for mission visualization
- Geocoding for address lookup
- Route planning tools

---

### 4. Forms Accept Raw JSON for Agent Configs

**Rule**: Don't build fancy configuration UIs for agent configs. Use a JSON editor component.

**Agent Config Input**:
- **Component**: JSON viewer/editor (collapsible tree)
- **Validation**: JSON syntax validation only
- **Help**: Show example JSON or link to agent documentation
- **Default**: Empty JSON object `{}` or example config

**Why**:
- Agent configs are still evolving
- Different agents need different configs
- Building form UIs for each agent type is premature
- JSON is flexible and developer-friendly

**Design Requirements**:
- JSON editor with syntax highlighting
- Collapsible/expandable nodes
- Copy/paste support
- Validation errors shown inline
- Example configs available (tooltip or link)

**Avoid**:
- Form builders for agent configs
- Wizards for agent setup
- Drag-and-drop config builders
- Agent-specific form fields (until patterns stabilize)

**Post-MVP**:
- Once agent config patterns stabilize, build form UIs for common agents
- Keep JSON editor as "Advanced" option

---

## Additional MVP Constraints

### 5. No Multi-Select Everything

**Rule**: Only allow multi-select where it's essential (edge attachment to missions). Everything else is single-select.

**Multi-Select Allowed**:
- Attaching multiple edges to a mission
- Selecting multiple artifacts for download
- Filtering missions by multiple statuses (optional)

**Single-Select Required**:
- Mission selection (one mission at a time)
- Dispatch selection (one dispatch at a time)
- Agent type selection (one at a time in builder)
- Report viewing (one report at a time)

**Avoid**:
- Bulk operations (delete multiple, start multiple)
- Multi-select in tables (unless essential)
- Complex selection modes

---

### 6. No Real-Time Updates (Polling Only)

**Rule**: Use polling for live status updates. No WebSockets or Server-Sent Events in MVP.

**Polling Strategy**:
- **Active pages**: Poll every 5-10 seconds (dispatch monitor, mission detail)
- **Inactive pages**: Don't poll (save bandwidth)
- **Manual refresh**: Always provide "Refresh" button
- **Loading states**: Show spinner during poll

**Design Requirements**:
- Show "Last updated: 2 seconds ago" timestamp
- Subtle indicator when polling (optional)
- "Refresh" button always available
- Don't auto-refresh on scroll or other interactions

**Avoid**:
- WebSocket connections
- Real-time push notifications
- Complex state synchronization

**Post-MVP**:
- WebSocket support for true real-time updates
- Push notifications for important events

---

### 7. Simple Error Handling

**Rule**: Show errors inline or in toasts. No complex error recovery flows.

**Error Display**:
- **Form errors**: Show below field, red text
- **API errors**: Show toast notification + inline message if on detail page
- **404 errors**: Show friendly "Not found" page with "Back" button
- **Network errors**: Show "Connection failed" toast with retry button

**Error Recovery**:
- **Retry**: Simple "Retry" button for failed actions
- **Go back**: "Back" button or breadcrumb navigation
- **Cancel**: "Cancel" button on modals/forms

**Avoid**:
- Complex error recovery workflows
- Error state machines
- Retry with exponential backoff UI
- Error analytics/reporting in MVP

---

### 8. No Advanced Filtering/Search

**Rule**: Basic filtering only. No complex search, no saved filters, no advanced query builders.

**Basic Filtering Allowed**:
- Missions: Filter by status (dropdown)
- Dispatches: Filter by status (dropdown)
- Fleet: Filter by online/offline (optional)

**Search** (if needed):
- Simple text search: Mission name, Dispatch name
- Search in current list only (no global search)
- No autocomplete, no suggestions

**Avoid**:
- Advanced search with multiple criteria
- Saved search filters
- Query builders
- Full-text search across all entities
- Search history

**Post-MVP**:
- Advanced filtering
- Global search
- Saved filters

---

### 9. No User Management in MVP

**Rule**: Assume single-user or pre-configured users. No user management UI.

**Authentication**:
- Login page only
- JWT token handling
- Session expiration handling

**Avoid**:
- User registration
- User profile management
- Role-based access control UI
- Team/organization management
- User invitations

**Post-MVP**:
- User management
- Role-based permissions
- Team collaboration features

---

### 10. No Export/Import Features (Except Reports)

**Rule**: Only allow exporting reports/artifacts. No bulk data export, no configuration import/export.

**Export Allowed**:
- Dispatch reports (as JSON or PDF)
- Agent reports (as JSON)
- Artifacts (download individual files)
- Compliance report (optional)

**Avoid**:
- Export missions/dispatches as JSON
- Import mission templates
- Bulk data export
- Configuration backup/restore
- CSV exports of lists

**Post-MVP**:
- Mission templates
- Bulk operations
- Data export for analytics

---

## Design Checklist

Before finalizing designs, verify:

- [ ] Each page has exactly one primary CTA
- [ ] Location inputs are lat/lon + address (no map widgets)
- [ ] Agent configs use JSON editor (no form builders)
- [ ] Navigation emphasizes mission-centric flows
- [ ] No complex filtering/search beyond basics
- [ ] Error handling is simple (inline + toasts)
- [ ] No user management features
- [ ] No bulk operations
- [ ] Polling for updates (no WebSockets)
- [ ] Export limited to reports/artifacts

## When to Break These Rules

These rules are for **MVP only**. Break them if:
1. **User feedback** indicates a rule is blocking critical workflows
2. **Technical requirements** demand it (e.g., compliance requires audit logs)
3. **Post-MVP** features are being designed (clearly label as "Future")

## Communication with Designer

**Tell your designer explicitly**:
> "These are MVP constraints. We're building the minimum viable product first. We can add complexity later based on user feedback. If you think a rule should be broken, let's discuss it, but default to keeping it simple."

**Designer Questions to Answer**:
- "Can we add [feature]?" → "Is it in the 8-10 core screens? If not, it's post-MVP."
- "What about [edge case]?" → "Handle it simply (error message, disabled state), don't build a feature for it."
- "Users might want [advanced feature]?" → "Note it for post-MVP, but don't build it now."
