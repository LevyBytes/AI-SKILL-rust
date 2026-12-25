# Cargo 1.80 (2024-07-25): docs and internal changes

## Documentation

- cargo-package: Clarify no guarantee of VCS provenance.
  [#13984](https://github.com/rust-lang/cargo/pull/13984)
- cargo-metadata: Clarify dash replacement rule in Cargo target names.
  [#13887](https://github.com/rust-lang/cargo/pull/13887)
- config: Fix wrong type of `rustc-flags` in build script overrides.
  [#13957](https://github.com/rust-lang/cargo/pull/13957)
- resolver: Add README for `resolver-tests`.
  [#13977](https://github.com/rust-lang/cargo/pull/13977)
- contrib: Update UI example code in contributor guide.
  [#13864](https://github.com/rust-lang/cargo/pull/13864)
- Fix libcurl proxy documentation link.
  [#13990](https://github.com/rust-lang/cargo/pull/13990)
- Add missing `CARGO_MAKEFLAGS` env for plugins.
  [#13872](https://github.com/rust-lang/cargo/pull/13872)
- Include CircleCI reference in the Continuous Integration chapter.
  [#13850](https://github.com/rust-lang/cargo/pull/13850)

## Internal

- ci: Don't check `cargo` against beta channel.
  [#13827](https://github.com/rust-lang/cargo/pull/13827)
- test: Set safe.directory for git repo in apache container.
  [#13920](https://github.com/rust-lang/cargo/pull/13920)
- test: Silence warnings running embedded unittests.
  [#13929](https://github.com/rust-lang/cargo/pull/13929)
- test: Update test formatting due to nightly rustc changes.
  [#13890](https://github.com/rust-lang/cargo/pull/13890)
  [#13901](https://github.com/rust-lang/cargo/pull/13901)
  [#13964](https://github.com/rust-lang/cargo/pull/13964)
- test: Make `git::use_the_cli` test truly locale independent.
  [#13935](https://github.com/rust-lang/cargo/pull/13935)
- cargo-test-support: Transition direct assertions from cargo-test-support to snapbox.
  [#13980](https://github.com/rust-lang/cargo/pull/13980)
- cargo-test-support: Auto-redact elapsed time.
  [#13973](https://github.com/rust-lang/cargo/pull/13973)
- cargo-test-support: Clean up unnecessary uses of `match_exact`.
  [#13879](https://github.com/rust-lang/cargo/pull/13879)
- Split `RecursivePathSource` out of `PathSource`.
  [#13993](https://github.com/rust-lang/cargo/pull/13993)
- Adjust custom errors from cert-check due to libgit2 1.8 change.
  [#13970](https://github.com/rust-lang/cargo/pull/13970)
- Move diagnostic printing to Shell.
  [#13813](https://github.com/rust-lang/cargo/pull/13813)
- Update dependencies.
  [#13834](https://github.com/rust-lang/cargo/pull/13834)
  [#13840](https://github.com/rust-lang/cargo/pull/13840)
  [#13948](https://github.com/rust-lang/cargo/pull/13948)
  [#13963](https://github.com/rust-lang/cargo/pull/13963)
  [#13976](https://github.com/rust-lang/cargo/pull/13976)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
