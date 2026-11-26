# Systems lifecycle for Claude applications

*Module 5 · Screen 10 of 25 · S07C*

Teaching Requirements & Lifecycle · 8 min

The requirements you just captured are the first phase of a longer arc. This screen names that arc as the systems lifecycle, so the deployment, versioning, and boundary work in the rest of this module sits in the right phase rather than arriving as unrelated tasks.

## The lifecycle phases applied to a Claude application

A Claude application moves through the same lifecycle as any engineered system, with the model work mapped onto it:

- **Requirements:** capture functional and infrastructure needs
- **Design:** choose the platform, the model, and the trust boundaries
- **Build:** write the agent, tools, and prompts
- **Test:** evals, unit, integration, and end-to-end checks
- **Deploy:** pin the version, gate promotion on the eval
- **Operate:** instrument cost, latency, and errors; enforce guardrails
- **Iterate:** feed production findings back into requirements

The phases are the same ones the earlier modules taught one at a time. Identifying them as a lifecycle is what shows how they connect.

## Gating between phases

A gate is a decision to move from one phase to the next, and it is where a regulated engagement keeps control. You do not move from design to build until the platform satisfies the residency requirement; you do not move from deploy toward full production until the new version clears the eval against the pinned baseline. Placing engineering work in the right phase, and refusing to skip a gate, is what keeps a Claude application reviewable.

### Handles well

Placing each piece of engineering work in the lifecycle phase it belongs to, with a defined artifact and gate.

### Adds cost or complexity

Gating between phases adds checkpoints a team under deadline is tempted to skip.

### Use a different approach

A one-off experiment may collapse phases, but a regulated deployment cannot.
---

[← Previous](../04-requirements-lifecycle/s07b-checkpoint-3-extract-the-requirements.md) · [Module index](../README.md) · [Next →](../04-requirements-lifecycle/s07d-checkpoint-4-place-the-work-in-the-right-phase.md)
