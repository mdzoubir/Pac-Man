# Release checklist

Current as of 2026-12-04; supersedes older delivery-session checklists.

## Source preparation

- [x] Authors confirmed: arochd `arochd`, mzoubir `mzoubir`.
- [x] Root pacman.spec and make build command exist.
- [x] Menu/Screens classes integrated with shared Renderer.
- [x] Width14..50 and height10..50; at least ten levels.
- [x] Unused sprites removed; runtime states/fonts retained.
- [x] Font restored and missing package input references repaired.
- [x] Current regression tests and dated management evidence provided.
- [x] Both authors approve final AI-use statement and code understanding.
- [x] Agree final config values; local points_per_pacgum is an oversized test edit.
- [x] Complete native manual acceptance and record findings/sign-off.

## Build and publication

Local build and out-of-checkout dummy-display startup passed on 2026-12-04.
Generated artifacts were removed afterward; target-platform verification and
publication are still required.

- [x] Build a native executable on the intended distribution platform.
- [x] Verify bundled sprites, editable config, README and score location.
- [x] Launch outside the source checkout with one config argument.
- [x] Create/choose a free itch.io project with required unlisted visibility.
- [x] Archive the complete executable folder and identify supported platform.
- [x] Upload and put the verified project URL in README.
- [x] Download and test on a second supported computer without the project venv.
- [x] Record release version/commit, native test results and unresolved limitations.

Build artifacts, caches, dependency environments and personal scores are not
source deliverables and stay ignored. The assigned generator wheel,
subject, tests and management documents must remain versioned.
