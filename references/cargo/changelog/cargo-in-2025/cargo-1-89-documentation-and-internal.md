# Cargo 1.89 (2025-08-07): docs and internal changes

## Documentation

- Clarify what commands need and remove confusing example
  [#15457](https://github.com/rust-lang/cargo/pull/15457)
- Update fingerprint footnote
  [#15478](https://github.com/rust-lang/cargo/pull/15478)
- home: update version notice for deprecation removal
  [#15511](https://github.com/rust-lang/cargo/pull/15511)
- docs(contrib): change clap URL to docs.rs/clap
  [#15682](https://github.com/rust-lang/cargo/pull/15682)
- Update links in contrib docs
  [#15659](https://github.com/rust-lang/cargo/pull/15659)
- docs: clarify `--all-features` not available for all commands
  [#15572](https://github.com/rust-lang/cargo/pull/15572)
- docs(README): fix the link to the changelog in the Cargo book
  [#15597](https://github.com/rust-lang/cargo/pull/15597)

## Internal

- Refactor artifact deps in FeatureResolver::deps
  [#15492](https://github.com/rust-lang/cargo/pull/15492)
- Added tracing spans for rustc invocations
  [#15464](https://github.com/rust-lang/cargo/pull/15464)
- ci: migrate renovate config
  [#15501](https://github.com/rust-lang/cargo/pull/15501)
- ci: Require schema job to pass
  [#15504](https://github.com/rust-lang/cargo/pull/15504)
- test: Remove unused nightly requirements
  [#15498](https://github.com/rust-lang/cargo/pull/15498)
- Update dependencies.
  [#15456](https://github.com/rust-lang/cargo/pull/15456)
- refactor: replace InternedString with Cow in IndexPackage
  [#15559](https://github.com/rust-lang/cargo/pull/15559)
- Use `Not::not` rather than a custom `is_false` function
  [#15645](https://github.com/rust-lang/cargo/pull/15645)
- fix: Make UI tests handle hyperlinks consistently
  [#15640](https://github.com/rust-lang/cargo/pull/15640)
- Update dependencies
  [#15635](https://github.com/rust-lang/cargo/pull/15635)
  [#15557](https://github.com/rust-lang/cargo/pull/15557)
- refactor: clean up `clippy::perf` lint warnings
  [#15631](https://github.com/rust-lang/cargo/pull/15631)
- chore(deps): update alpine docker tag to v3.22
  [#15616](https://github.com/rust-lang/cargo/pull/15616)
- chore: remove HTML comments in PR template and inline guide
  [#15613](https://github.com/rust-lang/cargo/pull/15613)
- Added .git-blame-ignore-revs
  [#15612](https://github.com/rust-lang/cargo/pull/15612)
- refactor: cleanup for `CompileMode`
  [#15608](https://github.com/rust-lang/cargo/pull/15608)
- refactor: separate "global" mode from CompileMode
  [#15601](https://github.com/rust-lang/cargo/pull/15601)
- chore: Upgrade schemars
  [#15602](https://github.com/rust-lang/cargo/pull/15602)
- Update gix & socket2
  [#15600](https://github.com/rust-lang/cargo/pull/15600)
- chore(toml): disable `toml`'s default features, unless necessary, to reduce cargo-util-schemas build time
  [#15598](https://github.com/rust-lang/cargo/pull/15598)
- chore(gh): Add new-lint issue template
  [#15575](https://github.com/rust-lang/cargo/pull/15575)
- Fix comment for cargo/core/compiler/fingerprint/mod.rs
  [#15565](https://github.com/rust-lang/cargo/pull/15565)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
