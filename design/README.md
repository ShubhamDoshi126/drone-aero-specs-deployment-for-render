# UI/UX Design Documentation

This directory contains comprehensive design documentation for the AeroPulse platform MVP UI/UX. These documents should be provided to your UI/UX designer along with the API specifications.

## Documents Overview

### 1. [MVP Information Architecture + Navigation](./01-mvp-information-architecture.md)
Defines the primary and secondary navigation structure. Helps designers avoid over-designing by focusing on core navigation items.

### 2. [Data Objects (UI-level)](./02-data-objects-ui-level.md)
A table defining the first-class objects the UI will CRUD: Drone, Payload, Edge Device, Mission, Dispatch, Report, Compliance Posture. This clarifies what the UI screens will manage.

### 3. [Golden Path Flow (5 Steps)](./03-golden-path-flow.md)
A single diagram/flow showing the primary user workflow:
1. Add Edge Device
2. Discover Specs
3. Create Mission + Attach Edges
4. Create Dispatch + Start
5. View Reports

This prevents designers from inventing flows that don't map to the APIs.

### 4. [UI States & Errors](./04-ui-states-errors.md)
Defines exactly which states matter visually:
- Mission status: planned/active/stopped/archived
- Dispatch status: created/running/stopped/failed/completed
- Detection running: true/false
- Error patterns: 401/403, 409, 404, etc.

### 5. [Figma Screens Checklist](./05-figma-screens-checklist.md)
Lists the 8-10 core screens needed for MVP:
- Authentication (2 screens)
- Fleet (2 screens)
- Missions (3 screens)
- Dispatch (2 screens)
- Reports (1 screen)
- Compliance (1 screen)

### 6. [Component Library](./06-component-library.md)
Defines reusable components to create once in Figma:
- Status badges
- Edge connectivity pills
- JSON viewer
- Artifact list
- Confirm modals
- Toast notifications
- Form components
- Layout components

### 7. [MVP UX Rules](./07-mvp-ux-rules.md)
Explicit design constraints to keep MVP simple:
- Everything lives under "Mission"
- One primary CTA per page
- No complex map tooling
- Forms accept raw JSON for agent configs
- Additional constraints for simplicity

## How to Use These Documents

### For Designers

1. **Start with Information Architecture** - Understand the navigation structure
2. **Review Data Objects** - Know what entities you're designing for
3. **Study Golden Path Flow** - Understand the primary user journey
4. **Reference UI States & Errors** - Design for all required states
5. **Use Figma Screens Checklist** - Build only the listed screens
6. **Create Component Library** - Build reusable components first
7. **Follow MVP UX Rules** - Keep it simple, avoid over-engineering

### For Developers

These documents provide:
- Clear requirements for UI components
- State management requirements
- Error handling patterns
- Navigation structure
- API integration points

### For Product Managers

These documents ensure:
- MVP scope is clearly defined
- Design aligns with API capabilities
- User flows map to backend implementation
- Complexity is minimized for initial release

## Related Documentation

- **API Specifications**: See `../edge-api-spec.yaml` and `../backend-api-spec.yaml`
- **Swagger Documentation**: See `../docs/` directory
- **Main README**: See `../README.md`

## Design Deliverables Checklist

When handing off to a designer, provide:

- [x] API specifications (edge-api-spec.yaml, backend-api-spec.yaml)
- [x] MVP Information Architecture document
- [x] Data Objects table
- [x] Golden Path Flow diagram
- [x] UI States & Errors documentation
- [x] Figma Screens Checklist
- [x] Component Library requirements
- [x] MVP UX Rules

## Design Review Process

1. **Wireframes**: Review against Golden Path Flow and Screen Checklist
2. **Component Library**: Verify all required components are designed
3. **States**: Verify all states (loading, error, success) are designed
4. **Navigation**: Verify navigation matches Information Architecture
5. **UX Rules**: Verify MVP constraints are followed

## Post-MVP Considerations

These documents focus on MVP only. Post-MVP features to consider:
- Advanced filtering and search
- Interactive maps
- Agent config form builders
- User management
- Bulk operations
- Real-time updates (WebSockets)
- Advanced reporting and analytics

## Questions?

If you have questions about these design documents:
1. Review the relevant document section
2. Check the API specifications for technical details
3. Refer to MVP UX Rules for design constraints
4. Discuss with product/engineering team

---

**Last Updated**: Initial version  
**Version**: 1.0  
**Status**: Ready for designer handoff
