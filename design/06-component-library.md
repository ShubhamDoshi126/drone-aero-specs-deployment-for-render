# Component Library Requirements

This document lists the **reusable components** that should be created once in Figma and reused everywhere. This speeds up development implementation significantly.

## Core Components

### 1. Status Badge

**Variants**:
- Mission status: `planned`, `active`, `stopped`, `archived`
- Dispatch status: `created`, `running`, `stopped`, `failed`, `completed`
- Agent status: `queued`, `running`, `succeeded`, `failed`, `canceled`
- Detection status: `detecting`, `idle`

**Design Specs**:
- Size: Small (for tables), Medium (for cards), Large (for headers)
- Colors:
  - Planned/Created/Queued: Blue/Gray
  - Active/Running/Detecting: Green (with optional pulse animation)
  - Stopped: Yellow/Orange
  - Failed: Red
  - Completed/Succeeded: Green (solid, no animation)
  - Archived: Gray
- Typography: Small, uppercase, semibold
- Border radius: 4-8px (pill shape)

**Usage**:
- Tables: Small badge in status column
- Cards: Medium badge next to title
- Detail pages: Large badge in header

---

### 2. Edge Connectivity Pill

**Variants**:
- `online` - Green dot + "Online" text
- `offline` - Red dot + "Offline" text
- `unknown` - Gray dot + "Unknown" text
- `connecting` - Yellow dot + "Connecting..." text (with spinner)

**Design Specs**:
- Dot indicator: 8px circle, colored
- Text: Small, regular weight
- Layout: Horizontal (dot + text)
- Spacing: 4px between dot and text

**Usage**:
- Fleet list: Show in status column
- Edge device detail: Show in header
- Mission detail: Show next to each attached edge

---

### 3. JSON Viewer Component

**Purpose**: Display JSON data in a collapsible, readable format

**Features**:
- Collapsible tree structure (expand/collapse nodes)
- Syntax highlighting (keys, strings, numbers, booleans)
- Copy button (copy entire JSON or selected node)
- Search/filter (optional for large JSON)
- Line numbers (optional)

**Design Specs**:
- Font: Monospace font (e.g., 'Courier New', 'Monaco', 'Consolas')
- Background: Light gray (#f5f5f5) or dark theme option
- Border: 1px solid #ddd
- Padding: 12px
- Max height: 400px with scroll

**Usage**:
- Agent config display (in Dispatch Builder)
- Metadata display (in Mission/Dispatch detail)
- Metrics display (in Reports)
- API response debugging (optional dev mode)

**States**:
- Default (collapsed root)
- Expanded (showing all nodes)
- Loading (fetching JSON)
- Error (invalid JSON)

---

### 4. Artifact List Component

**Purpose**: Display list of artifacts (videos, images, logs, etc.) with download/open actions

**Layout**:
- Table or card list format
- Columns/Cards show:
  - Type icon (video, image, json, log, pcap, other)
  - Name (truncated if long)
  - Type label (badge)
  - Size (if available, e.g., "2.3 MB")
  - Actions: Download, Open (if viewable), Copy URI

**Design Specs**:
- Row height: 48-56px
- Type icons: 24x24px, colored by type
  - Video: Blue
  - Image: Green
  - JSON: Purple
  - Log: Gray
  - PCAP: Orange
  - Other: Default gray
- Actions: Icon buttons, 32x32px
- Hover state: Highlight row/card

**Usage**:
- Reports viewer: Show dispatch/agent outputs
- Mission detail: Show ingested artifacts (if displayed)
- Edge device detail: Show available artifacts (if applicable)

**States**:
- Default (list items)
- Loading (fetching artifacts)
- Empty (no artifacts)
- Error (failed to load)

---

### 5. Confirm Modals

**Purpose**: Confirm destructive or important actions

**Variants**:
- **Start Action**: "Start Mission?", "Start Dispatch?"
- **Stop Action**: "Stop Mission?", "Stop Dispatch?"
- **Delete Action**: "Delete Edge Device?", "Delete Dispatch?"
- **Archive Action**: "Archive Mission?"

**Layout**:
- Modal overlay (dark background, 50% opacity)
- Modal content (white background, centered)
- Title: Action name (e.g., "Start Mission?")
- Body: Description of what will happen
- Actions:
  - Primary button (e.g., "Start", "Stop", "Delete") - Red for destructive
  - Secondary button ("Cancel") - Gray/outline

**Design Specs**:
- Modal width: 400-500px
- Border radius: 8px
- Padding: 24px
- Button spacing: 12px
- Typography: Title (18px, semibold), Body (14px, regular)

**Usage**:
- Before starting/stopping missions/dispatches
- Before deleting resources
- Before archiving missions

---

### 6. Toast Notifications

**Purpose**: Show temporary success/error/info messages

**Variants**:
- **Success**: Green background, checkmark icon
- **Error**: Red background, X icon
- **Info**: Blue background, info icon
- **Warning**: Yellow/Orange background, warning icon

**Content Types**:
- "202 Accepted" (for async operations)
- "Success: Mission created"
- "Error: Token expired"
- "Info: Dispatch queued"

**Design Specs**:
- Position: Top-right corner (or bottom-right)
- Width: 300-400px
- Padding: 16px
- Border radius: 4-8px
- Shadow: Subtle drop shadow
- Auto-dismiss: 3-5 seconds (user can dismiss manually)
- Animation: Slide in from right, fade out

**Layout**:
- Icon (left): 20x20px
- Message (center): 14px text, flexible width
- Dismiss button (right): X icon, 20x20px

**Usage**:
- After API calls (success/error)
- After form submissions
- After file uploads/downloads
- System notifications

---

## Form Components

### 7. Text Input

**Variants**:
- Default (single line)
- Multiline (textarea)
- Number input (with +/- controls)
- Date/Time picker
- Search input (with search icon)

**States**:
- Default
- Focused (blue border)
- Error (red border + error message below)
- Disabled (grayed out)
- Loading (with spinner, for async validation)

**Design Specs**:
- Height: 40px (single line), auto (multiline)
- Border: 1px solid #ddd
- Border radius: 4px
- Padding: 12px
- Font: 14px, regular

---

### 8. Dropdown / Select

**Variants**:
- Single select
- Multi-select (with checkboxes)
- Searchable dropdown (for long lists)

**States**:
- Default
- Open (expanded)
- Selected (highlighted option)
- Disabled

**Design Specs**:
- Height: 40px (closed)
- Max height: 300px (open, with scroll)
- Option height: 40px
- Hover state: Light gray background

---

### 9. Button

**Variants**:
- Primary (solid, colored background)
- Secondary (outline)
- Tertiary (text only)
- Destructive (red, for delete actions)
- Icon button (icon only, circular)

**Sizes**:
- Small (32px height)
- Medium (40px height) - default
- Large (48px height)

**States**:
- Default
- Hover
- Active/Pressed
- Disabled
- Loading (with spinner)

**Design Specs**:
- Border radius: 4-8px
- Padding: 12px 24px (medium)
- Font: 14px, semibold
- Min width: 100px (for primary actions)

---

## Layout Components

### 10. Data Table

**Purpose**: Display tabular data with sorting, filtering, pagination

**Features**:
- Sortable columns (click header to sort)
- Row selection (checkbox column, optional)
- Row actions (menu button per row)
- Pagination (bottom)
- Empty state (when no data)

**Design Specs**:
- Header: 48px height, semibold, gray background
- Rows: 56px height, alternating row colors (optional)
- Borders: 1px solid #e0e0e0 between rows
- Hover: Light gray background on row

**Usage**:
- Fleet list
- Missions list
- Agent instances table
- Artifact list (table variant)

---

### 11. Card

**Purpose**: Container for related content

**Variants**:
- Default (white background, shadow)
- Elevated (more shadow, for hover states)
- Outlined (border instead of shadow)

**Design Specs**:
- Border radius: 8px
- Padding: 16-24px
- Shadow: Subtle (0 2px 4px rgba(0,0,0,0.1))
- Spacing: 16px margin between cards

**Usage**:
- Mission cards (in list view)
- Compliance cards
- Summary cards (in dashboards)

---

### 12. Tabs

**Purpose**: Organize content into sections

**Design Specs**:
- Tab height: 40px
- Active tab: Colored underline or background
- Inactive tab: Gray text
- Border: 1px solid #e0e0e0 (bottom of tab bar)
- Spacing: 24px between tabs

**Usage**:
- Edge Device Detail (Overview, Payloads, Models, Health)
- Reports (Dispatch Report, Agent Reports)

---

## Component Relationships

```
Status Badge
├── Used in: Tables, Cards, Detail headers
└── Variants: Mission, Dispatch, Agent, Detection

Edge Connectivity Pill
├── Used in: Fleet list, Edge detail, Mission detail
└── States: Online, Offline, Unknown, Connecting

JSON Viewer
├── Used in: Agent config, Metadata, Metrics
└── Features: Collapsible, Copy, Search

Artifact List
├── Used in: Reports, Mission detail
└── Actions: Download, Open, Copy URI

Confirm Modal
├── Used for: Start, Stop, Delete, Archive
└── Variants: Info, Warning, Destructive

Toast Notification
├── Used for: Success, Error, Info, Warning
└── Auto-dismiss: 3-5 seconds
```

## Design System Requirements

When creating these components, also define:

1. **Color Palette**: Primary, secondary, success, error, warning colors
2. **Typography Scale**: Headings (H1-H4), Body, Caption, Code
3. **Spacing Scale**: 4px, 8px, 12px, 16px, 24px, 32px, 48px
4. **Shadow Scale**: Subtle, Medium, Elevated
5. **Border Radius**: Small (4px), Medium (8px), Large (12px)
6. **Icon Library**: Consistent icon set (e.g., Material Icons, Feather Icons)

## Implementation Notes

- **Create variants**: Use Figma variants for component states (default, hover, active, disabled)
- **Auto-layout**: Use Figma auto-layout for responsive components
- **Component properties**: Use Figma component properties for easy customization
- **Documentation**: Add notes in Figma explaining when to use each component
- **Design tokens**: Export design tokens (colors, spacing, typography) for dev handoff
