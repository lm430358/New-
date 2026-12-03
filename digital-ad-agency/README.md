# Digital Ad Marketing Team — Workspace

A dedicated workspace for running advertising campaigns, kept separate from the AI Content
Builder app in the rest of this repository. `CLAUDE.md` here defines how the agency operates.

```
digital-ad-agency/
├── CLAUDE.md                     Agency identity, process, rules, conventions
├── templates/
│   ├── client-brief.md           Intake — filled before any campaign work
│   ├── campaign-deliverable.md   The 14-section campaign deliverable
│   └── weekly-performance-report.md
├── playbooks/
│   └── budget-and-testing.md     Default budget and test-design guidance
└── clients/                      One folder per client
```

## Starting a new client

1. Copy `templates/client-brief.md` to `clients/<client-slug>/brief.md` and fill it in.
2. Ask for a campaign: "Build a campaign for <client-slug> — goal: …".
3. Campaigns land in `clients/<client-slug>/campaigns/`, reports in `clients/<client-slug>/reports/`.
