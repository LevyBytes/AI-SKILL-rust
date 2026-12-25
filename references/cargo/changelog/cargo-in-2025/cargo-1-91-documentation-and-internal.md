# Cargo 1.91 (2025-10-30): docs and internal changes

## Documentation

- Clarify that `cargo doc --no-deps` is cumulative and won’t delete prev
  [#15800](https://github.com/rust-lang/cargo/pull/15800)
- Switch from `--nocapture` to `--no-capture` in docs and help text.
  [#15930](https://github.com/rust-lang/cargo/pull/15930)
- Mention how Cargo fetch git submodules
  [#15853](https://github.com/rust-lang/cargo/pull/15853)
  [#15860](https://github.com/rust-lang/cargo/pull/15860)
- Link out to the Plumbing commands effort
  [#15821](https://github.com/rust-lang/cargo/pull/15821)
- Switch to using native mdbook fragment redirects
  [#15861](https://github.com/rust-lang/cargo/pull/15861)
- Reorder `lto` options in profiles
  [#15841](https://github.com/rust-lang/cargo/pull/15841)
  [#15855](https://github.com/rust-lang/cargo/pull/15855)

## Internal

- Replace ad-hoc flock implementation with std flock
  [#15935](https://github.com/rust-lang/cargo/pull/15935)
  [#15941](https://github.com/rust-lang/cargo/pull/15941)
- Prepare for annotate-snippets `Report`s being generated in more places
  [#15920](https://github.com/rust-lang/cargo/pull/15920)
  [#15926](https://github.com/rust-lang/cargo/pull/15926)
- test: avoid hardcoded target spec json
  [#15880](https://github.com/rust-lang/cargo/pull/15880)
- test: Ensure consistent behavior regardless of rustup use
  [#15949](https://github.com/rust-lang/cargo/pull/15949)
- test: Switch more expected results to snapshots for credential process
  [#15929](https://github.com/rust-lang/cargo/pull/15929)
- ci: Add Arm64 Windows CI jobs
  [#15790](https://github.com/rust-lang/cargo/pull/15790)
- ci: remove x86_64-apple-darwin from CI and tests
  [#15831](https://github.com/rust-lang/cargo/pull/15831)
- Update dependencies.
  [#15795](https://github.com/rust-lang/cargo/pull/15795)
  [#15804](https://github.com/rust-lang/cargo/pull/15804)
  [#15815](https://github.com/rust-lang/cargo/pull/15815)
  [#15816](https://github.com/rust-lang/cargo/pull/15816)
  [#15819](https://github.com/rust-lang/cargo/pull/15819)
  [#15825](https://github.com/rust-lang/cargo/pull/15825)
  [#15832](https://github.com/rust-lang/cargo/pull/15832)
  [#15851](https://github.com/rust-lang/cargo/pull/15851)
  [#15898](https://github.com/rust-lang/cargo/pull/15898)
  [#15904](https://github.com/rust-lang/cargo/pull/15904)
  [#15909](https://github.com/rust-lang/cargo/pull/15909)
  [#15918](https://github.com/rust-lang/cargo/pull/15918)
  [#15950](https://github.com/rust-lang/cargo/pull/15950)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
