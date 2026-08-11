# ADR 2026-08-11-01: Restore the maintained noDRM DeDRM lineage

Status: Proposto

## Context

The project checkout was Apprentice Harper's DeDRM_tools v7.2.1, while the
acceptance environment runs Calibre 9.11 with Python 3.14 and already used
DeDRM 10.0.9. The original repository identifies itself as no longer
maintained and directs users to noDRM's fork. The live KFX also requires the
separate KFX Input plugin and the eInk device key associated with the book.

## Decision

Restore the repository from the locally available noDRM 10.0.9 source lineage
and keep the maintained KFX Input plugin as the format boundary. Apply
compatibility changes only where the Calibre 9.11 import path proves a runtime
incompatibility.

## Premises

- The user owns or is authorized to read the local Kindle content and its
  device key.
- Amazon KFX DRM and its sidecar layout can change independently of Calibre.
- The live Calibre environment, not a build-only test, is the acceptance
  authority.

## Alternatives considered

- Keep v7.2.1 as the baseline: rejected because it is the historical,
  unmaintained lineage and does not match the installed DeDRM behavior.
- Replace KFX Input or reimplement KFX parsing: rejected because KFX Input
  2.33.0 already parses the subject after DeDRM supplies the required files.
- Treat the bare KFX as sufficient: rejected because the Gather plugin
  demonstrably requires the `.sdr` voucher sidecar for this eInk book.

## Consequences

The project tracks the same major lineage as the installed Calibre plugin and
can reproduce the live acceptance path. The workflow remains dependent on the
user's legitimate device serial and on preserving the KFX `.sdr` directory
structure. Protected content and device credentials remain local fixtures and
are not committed.

## Reconsider when

Revisit this decision if noDRM publishes a newer compatible release, Calibre
changes its vendoring/import policy, KFX Input changes its sidecar contract, or
the user's source device changes DRM/container behavior.
