# Publishing jwtrs

Push to master using Conventional Commits. The highest change since the
current Cargo.toml version tag wins, including scoped commits.

- `fix:`, `perf:` and `revert:` increment patch.
- `feat:` increments minor.
- `feat!:`, any other type with `!`, or a `BREAKING CHANGE:` footer increments major, even before 1.0.
- Other changes alone skip publishing. Pull requests only run tests.

After successful tests and a dry run, GitHub Actions pushes the version
commit and plain SemVer tag together, then publishes via the crates-io
environment. The built-in GitHub token prevents recursive push runs.

If the upload fails after the tag was pushed, confirm that the version is
absent from crates.io. While master still points to the release commit,
use Actions → Rust → Run workflow on master to retry the same version.
