# Release checklist

Current as of 2026-12-04; supersedes older delivery-session checklists.

## Source preparation

- [x] Authors confirmed: Aiman `arochd`, Zoubir `mzoubir`.
- [x] Root build.spec and make build command exist.
- [x] Menu/Screens classes integrated with shared Renderer.
- [x] Width14..50 and height10..50; at least ten levels.
- [x] Unused sprites removed; runtime states/fonts retained.
- [x] Font license restored and missing package input references repaired.
- [x] Current regression tests and dated management evidence provided.
- [ ] Both authors approve final AI-use statement and code understanding.
- [ ] Agree final config values; local points_per_pacgum is an oversized test edit.
- [ ] Complete native manual acceptance and record findings/sign-off.

## Build and publication

Local build and out-of-checkout dummy-display startup passed on 2026-12-04.
Generated artifacts were removed afterward; target-platform verification and
publication are still required.

- [ ] Build a native executable on the intended distribution platform.
- [ ] Verify bundled sprites/license, editable config, README and score location.
- [ ] Launch outside the source checkout with one config argument.
- [ ] Create/choose a free itch.io project with required unlisted visibility.
- [ ] Archive the complete executable folder and identify supported platform.
- [ ] Upload and put the verified project URL in README.
- [ ] Download and test on a second supported computer without the project venv.
- [ ] Record release version/commit, native test results and unresolved limitations.

Build artifacts, caches, dependency environments and personal scores are not
source deliverables and stay ignored. The assigned generator wheel, license,
subject, tests and management documents must remain versioned.
