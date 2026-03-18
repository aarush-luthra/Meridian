# Meridian Pain Points

## Priority Scale

- P0: blocks core product trust or core workflow completion
- P1: seriously hurts adoption or efficiency
- P2: meaningful quality issue but not immediately blocking

## P0 Issues

### 1. No workflow guidance for new users

Problem:
Meridian expects users to follow a strict operational chain, but the interface does not teach that chain clearly.

Why it matters:
If a new user starts in the wrong place, they can feel stuck or think the product is incomplete. This is especially risky because the product only becomes valuable once a full chain exists.

Recommended fix:
- add a persistent workflow indicator
- add module prerequisites and “what comes next” hints
- add a guided first-run path

### 2. Empty states are not instructional

Problem:
Blank lists and tables do not explain what the user should create first or why the module matters.

Why it matters:
First-run experience feels cold and confusing, especially for operators who are not software-native.

Recommended fix:
- add contextual onboarding empty states
- explain purpose, action, and next step
- include direct CTA buttons

### 3. Traceability is not surfaced as a primary product action

Problem:
Forward and backward traceability exist, but they are not positioned as the most important capability Meridian offers.

Why it matters:
Traceability is the clearest reason a manufacturer would adopt Meridian. If it feels buried, the product value feels diluted.

Recommended fix:
- add traceability search to the dashboard
- add row-level trace actions from lots and finished goods
- redesign lineage output into a visual tree or timeline

## P1 Issues

### 4. QC hold and release lacks strong visual treatment

Problem:
High-stakes compliance states are not visually emphasized enough.

Why it matters:
Users need to understand instantly whether a lot is blocked, pending review, or safe to use. Weak status communication increases operational risk.

Recommended fix:
- add strong status badges across tables and detail views
- add confirmation and warning UX for hold actions
- add clearer release flow with notes or justification

### 5. Expiry alerts and FEFO guidance are passive

Problem:
The system can identify expiring lots and FEFO candidates, but the signals are not active enough.

Why it matters:
Users need prompts that lead to decisions, not just data panels they may ignore.

Recommended fix:
- add dashboard alert cards
- add action buttons like “use in batch,” “review lot,” or “record waste”
- prioritize FEFO lots inside production lot selection

### 6. Compliance exports are hidden

Problem:
PDF registers exist, but they are not prominent enough in the interface.

Why it matters:
Audit-ready exports are a major business benefit and should feel central, especially for factory owners and QA staff.

Recommended fix:
- rename the section to something explicit like “Compliance Registers”
- place exports on the dashboard or in a dedicated high-visibility area
- label them clearly as audit-ready PDFs

## P2 Issues

### 7. Module navigation is still too feature-list oriented

Problem:
The interface reflects system modules more than operator tasks.

Why it matters:
Users think in terms of receiving stock, starting production, checking quality, dispatching orders, and tracing issues, not in terms of isolated data tables.

Recommended fix:
- shift navigation toward operational tasks
- add quick actions and “attention needed” panels

### 8. Inventory insights need stronger connection to daily action

Problem:
Inventory, waste, and analytics exist, but they still feel like reporting views rather than operational controls.

Why it matters:
The biggest day-to-day value comes when data changes behavior on the floor.

Recommended fix:
- connect alerts to action
- make inventory exceptions visible at the top of related flows

### 9. Success states are not yet used as teaching moments

Problem:
After a user saves a record, the system could do more to guide them into the next step.

Why it matters:
This is a missed chance to reinforce workflow understanding without formal training.

Recommended fix:
- after supplier creation, prompt raw material intake
- after RM lot creation, prompt QC or production
- after FG lot creation, prompt dispatch or traceability

## Summary

Meridian’s main problems are no longer missing backend capability. The current bottleneck is product clarity:

- users need to understand what to do first
- the system must highlight the traceability value proposition
- compliance and inventory signals need clearer visual urgency

The highest-leverage next work is UX guidance, not more backend modules.
