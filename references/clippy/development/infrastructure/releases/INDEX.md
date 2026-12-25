# Releasing Clippy

- Open when a stable Rust release is due and the order of tasks is needed. [Releasing a Clippy version: the steps and the `upstream` remote](release-steps-and-remotes.md).
- Open when `cargo test` fails because the numbers in `Cargo.toml` are out of date. [Bumping the version with `cargo dev release bump_version`](bump-version.md).
- Open when the commit of the last sync has to be found, pushed to a release branch and tagged. [Updating the `beta` and `stable` branches and tagging the release](updating-branches-and-tagging.md).
- Open when the release and sync are done and the helper crate has to follow. [Publishing `clippy_utils` to crates.io](publish-clippy-utils.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
