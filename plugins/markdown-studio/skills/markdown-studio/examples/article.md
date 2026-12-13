# Your deployment is not done until you can roll it back

A deployment can look healthy while leaving a team unable to recover from an unexpected failure. Treat rollback as a design requirement, not a command you invent during an incident.

## Build a release decision around evidence

```mermaid
flowchart TD
    A[Deploy to staging] --> B{Smoke checks pass?}
    B -->|Yes| C[Request release approval]
    B -->|No| D[Investigate and restore]
    C --> E{Production healthy?}
    E -->|Yes| F[Observe]
    E -->|No| D
```

The flow separates verification, human approval and recovery. It is illustrative, not a report of an actual deployment.

## Practical checklist

- [ ] Identify the previous known-good release.
- [ ] Verify whether data migrations are reversible.
- [ ] Define the health signal and rollback decision owner.
- [ ] Rehearse restoration in a representative environment.

## Takeaway

A rollback plan is valuable when the recovery path is proven, owned and available to the people responding.
