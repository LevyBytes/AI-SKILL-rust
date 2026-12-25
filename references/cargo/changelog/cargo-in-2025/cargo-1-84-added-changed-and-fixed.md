# Cargo 1.84 (2025-01-09): new features, changes and fixes

[15fbd2f6...rust-1.84.0](https://github.com/rust-lang/cargo/compare/15fbd2f6...rust-1.84.0)

## Added

- 🎉 Stabilize resolver v3, a.k.a the MSRV-aware dependency resolver.
  The stabilization includes `package.resolver = "3"` in Cargo.toml,
  and the `[resolver]` table in Cargo configuration.
  ([RFC 3537](https://github.com/rust-lang/rfcs/blob/master/text/3537-msrv-resolver.md))
  ([manifest docs](../../cargo-reference/specifying-dependencies/dependency-resolution/resolver-versions.md))
  ([config docs](../../cargo-reference/configuration/resolver.md))
  [#14639](https://github.com/rust-lang/cargo/pull/14639)
  [#14662](https://github.com/rust-lang/cargo/pull/14662)
  [#14711](https://github.com/rust-lang/cargo/pull/14711)
  [#14725](https://github.com/rust-lang/cargo/pull/14725)
  [#14748](https://github.com/rust-lang/cargo/pull/14748)
  [#14753](https://github.com/rust-lang/cargo/pull/14753)
  [#14754](https://github.com/rust-lang/cargo/pull/14754)
- Added a new build script invocation `cargo::error=MESSAGE` to report error messages.
  ([docs](../../cargo-reference/build-scripts/output-instructions/error-and-warning-messages.md))
  [#14743](https://github.com/rust-lang/cargo/pull/14743)

## Changed

- ❗️ cargo-publish: Always include Cargo.lock in published crates.
  Originally it was only included for packages that have executables or examples
  for use with `cargo install`.
  [#14815](https://github.com/rust-lang/cargo/pull/14815)
- Dependency resolver performance improvements, including shared caching,
  reduced iteration overhead, and removing redundant fetches and clones.
  [#14663](https://github.com/rust-lang/cargo/pull/14663)
  [#14690](https://github.com/rust-lang/cargo/pull/14690)
  [#14692](https://github.com/rust-lang/cargo/pull/14692)
  [#14694](https://github.com/rust-lang/cargo/pull/14694)
- Deprecate `cargo verify-project`.
  [#14736](https://github.com/rust-lang/cargo/pull/14736)
- Add source replacement info when no matching package found during dependency resolving.
  [#14715](https://github.com/rust-lang/cargo/pull/14715)
- Hint for using `crates-io` when `[patch.crates.io]` found.
  [#14700](https://github.com/rust-lang/cargo/pull/14700)
- Normalize source paths of Cargo targets for better diagnostics.
  [#14497](https://github.com/rust-lang/cargo/pull/14497)
  [#14750](https://github.com/rust-lang/cargo/pull/14750)
- Allow registries to omit empty/default fields in index metadata JSON.
  Due to backward compatibility, crates.io continues to emit them.
  [#14838](https://github.com/rust-lang/cargo/pull/14838)
  [#14839](https://github.com/rust-lang/cargo/pull/14839)
- cargo-doc: display env vars in extra verbose mode.
  [#14812](https://github.com/rust-lang/cargo/pull/14812)
- cargo-fix: replace special-case handling of duplicate insert-only replacement.
  [#14765](https://github.com/rust-lang/cargo/pull/14765)
  [#14782](https://github.com/rust-lang/cargo/pull/14782)
- cargo-remove: when a dependency is not found, try suggesting other dependencies
  with similar names.
  [#14818](https://github.com/rust-lang/cargo/pull/14818)
- git: skip unnecessary submodule validations for fresh checkouts on Git dependencies.
  [#14605](https://github.com/rust-lang/cargo/pull/14605)
- git: Enhanced the error message for fetching Git dependencies when refspec not found.
  [#14806](https://github.com/rust-lang/cargo/pull/14806)
- git: Pass `--no-tags` by default to git CLI when `net.git-fetch-with-cli = true`.
  [#14688](https://github.com/rust-lang/cargo/pull/14688)

## Fixed

- Fixed old Cargos failing to read the newer format of dep-info in build caches.
  [#14751](https://github.com/rust-lang/cargo/pull/14751)
  [#14745](https://github.com/rust-lang/cargo/pull/14745)
- Fixed rebuild detection not respecting changes in the `[env]` table.
  [#14701](https://github.com/rust-lang/cargo/pull/14701)
  [#14730](https://github.com/rust-lang/cargo/pull/14730)
- cargo-fix: Added transactional semantics to `rustfix` to keep code fix in a
  valid state when multiple suggestions contain overlapping spans.
  [#14747](https://github.com/rust-lang/cargo/pull/14747)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-184-2025-01-09).
