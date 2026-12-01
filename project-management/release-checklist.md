# Release checklist

## Prepared locally (2026-11-23)

- [x] Root build.spec and reproducible `make build` command.
- [x] Bundled sprites, config, license and playing instructions.
- [ ] Build and verify the executable on the intended target platform.
- [x] Both source and executable require one config-file argument.
- [x] Tests, flake8 and required mypy flags pass locally.

## Requires team/account confirmation

- [x] Confirmed 42 logins: arochd (Aiman), mzoubir (Zoubir).
- [ ] Both authors approve AI-use statement, including separate tools/sessions.
- [ ] Set final config gameplay values (example still uses two dots for testing).
- [ ] Refresh static Instructions image to current C/K cheat controls.
- [ ] Zoubir performs interactive acceptance on real display.
- [ ] Create/choose itch.io project, downloadable native game, free price.
- [ ] Archive the complete executable folder and label its supported platform.
- [ ] Upload the archive to the chosen free unlisted/private project.
- [ ] Set unlisted/private visibility as required; do not claim public release yet.
- [ ] Copy actual project URL to README Distribution status.
- [ ] Download and test on another supported machine.

Build separately on each intended target platform. Keep the root spec and full
source in Git so the package can be regenerated during peer review.
