# Cargo 1.96 (2026-05-28): new features, changes and fixes

[f298b8c8...rust-1.96.0](https://github.com/rust-lang/cargo/compare/f298b8c8...rust-1.96.0)

## Added

- Support `target.'cfg(..)'.rustdocflags` in Cargo configuration.
  [#16846](https://github.com/rust-lang/cargo/pull/16846)
- cargo-help: display manpages for nested subcommands.
  For example, `cargo help report future-incompat`.
  [#16432](https://github.com/rust-lang/cargo/pull/16432)

## Changed

- Improved error message when searching for a parent workspace
  to explain why Cargo searches upward and suggest a workaround.
  [#16669](https://github.com/rust-lang/cargo/pull/16669)
- Clarified edition-related warning messages
  for `Cargo.toml` and scripts to use more consistent wording.
  [#16676](https://github.com/rust-lang/cargo/pull/16676)
- Shell completions complete `--config` and `--color` before command.
  [#16780](https://github.com/rust-lang/cargo/pull/16780)
- Split `build-dir` concurrency file lock into a dedicated lock
  while keeping a shared lock on `.cargo-lock` for running new
  and old Cargo concurrently on the same target directory.
  [#16708](https://github.com/rust-lang/cargo/pull/16708)
  [#16887](https://github.com/rust-lang/cargo/pull/16887)
- Dependency multiple locations now supports `git` with alternate registries.
  For example, `{ git = "https://...", registry = "my-registry" }`.
  [#16810](https://github.com/rust-lang/cargo/pull/16810)
- `term.progress.term-integration` detects Ptyxis terminal support.
  [#16730](https://github.com/rust-lang/cargo/pull/16730)
- Improve error messages to follow rustc diagnostic style.
  [#16795](https://github.com/rust-lang/cargo/pull/16795)
  [#16711](https://github.com/rust-lang/cargo/pull/16711)
- Exclude target directory from iCloud Drive sync on macOS
  [#16728](https://github.com/rust-lang/cargo/pull/16728)
- Set `CARGO` env var during `rustc -vV` target discovery probe
  [#16811](https://github.com/rust-lang/cargo/pull/16811)
- Hint at the expected auth scheme when a token is rejected by an alternate registry.
  [#16794](https://github.com/rust-lang/cargo/pull/16794)
- Warn on invalid jobserver file descriptors
  [#16843](https://github.com/rust-lang/cargo/pull/16843)
- cargo-clean: Validate that target directory is not a file
  [#16765](https://github.com/rust-lang/cargo/pull/16765)
- cargo-install: Warn when installing with a non-default toolchain
  [#16131](https://github.com/rust-lang/cargo/pull/16131)
- cargo-publish: Send `Content-Type: application/octet-stream` header with API requests
  [#16832](https://github.com/rust-lang/cargo/pull/16832)
- cargo-tree: clarify error message when `-i` is used without a package name
  [#16818](https://github.com/rust-lang/cargo/pull/16818)

## Fixed

- 🚨 [CVE-2026-5223](https://blog.rust-lang.org/2026/05/25/cve-2026-5223/)
  is a medium severity vulnerability regarding extraction of crate tarballs with symlinks.
  [#17030](https://github.com/rust-lang/cargo/pull/17030)
- 🚨 [CVE-2026-5222](https://blog.rust-lang.org/2026/05/25/cve-2026-5222/)
  is a low severity vulnerability regarding authentication with normalized URLs.
  [#17030](https://github.com/rust-lang/cargo/pull/17030)
- Preserve SCP-like submodule URLs for fetch. This was a regression in 1.94.
  [#16727](https://github.com/rust-lang/cargo/pull/16727)
  [#16744](https://github.com/rust-lang/cargo/pull/16744)
- Fix fetching git dependencies with non-default refspecs from
  non-GitHub hosts after a lockfile is created.
  [#16768](https://github.com/rust-lang/cargo/pull/16768)
- Fix panic when a package URL spec has a trailing `#` with no version.
  [#16754](https://github.com/rust-lang/cargo/pull/16754)
- cargo-publish: Fix silently hanging and timeout on circular dependency cycles in workspace publish.
  [#16722](https://github.com/rust-lang/cargo/pull/16722)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-196-2026-05-28).
