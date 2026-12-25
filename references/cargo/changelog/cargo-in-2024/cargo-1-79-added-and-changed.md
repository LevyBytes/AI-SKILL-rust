# Cargo 1.79 (2024-06-13): new features and changes

[2fe739fc...rust-1.79.0](https://github.com/rust-lang/cargo/compare/2fe739fc...rust-1.79.0)

## Added

- 🎉 `cargo add` respects `package.rust-version` a.k.a. MSRV when adding new
  dependencies. The behavior can be overridden by specifying a version requirement,
  or passing the `--ignore-rust-version` flag.
  ([RFC 3537](https://github.com/rust-lang/rfcs/blob/master/text/3537-msrv-resolver.md))
  [#13608](https://github.com/rust-lang/cargo/pull/13608)
- A new `Locking` status message shows dependency changes on any command.
  For `cargo update`, it also tells you if any dependency version is outdated.
  [#13561](https://github.com/rust-lang/cargo/pull/13561)
  [#13647](https://github.com/rust-lang/cargo/pull/13647)
  [#13651](https://github.com/rust-lang/cargo/pull/13651)
  [#13657](https://github.com/rust-lang/cargo/pull/13657)
  [#13759](https://github.com/rust-lang/cargo/pull/13759)
  [#13764](https://github.com/rust-lang/cargo/pull/13764)

## Changed

- ❗️ `RUSTC_WRAPPER`, `RUSTC_WORKSPACE_WRAPPER`, and variables from the `[env]`
  table now also apply to the initial `rustc -vV` invocation Cargo uses for
  probing rustc information.
  [#13659](https://github.com/rust-lang/cargo/pull/13659)
- ❗️ Turns dependencies like `foo = { optional = true }` from `version="*"`
  dependencies with a warning into errors.
  This behavior has been considered a bug from the beginning.
  [#13775](https://github.com/rust-lang/cargo/pull/13775)
- ❗️ Replace dashes with underscores also if `lib.name` is inferred from `package.name`.
  This change aligns to the documented behavior. One caveat is that JSON messages
  emitted by Cargo, like via `cargo metadata` or `--message-format=json`,
  will start reporting underscore lib names.
  [#12783](https://github.com/rust-lang/cargo/pull/12783)
- Switch to `gitoxide` for listing files. This improves the performance of
  build script and `cargo doc` for computing cache freshness,
  as well as fixes some subtle bugs for `cargo publish`.
  [#13592](https://github.com/rust-lang/cargo/pull/13592)
  [#13696](https://github.com/rust-lang/cargo/pull/13696)
  [#13704](https://github.com/rust-lang/cargo/pull/13704)
  [#13777](https://github.com/rust-lang/cargo/pull/13777)
- Warn on `-Zlints` being passed and no longer necessary.
  [#13632](https://github.com/rust-lang/cargo/pull/13632)
- Warn on unused `workspace.dependencies` keys on virtual workspaces.
  [#13664](https://github.com/rust-lang/cargo/pull/13664)
- Emit 1.77 build script syntax error only when msrv is incompatible.
  [#13808](https://github.com/rust-lang/cargo/pull/13808)
- Don't warn on `lints.rust.unexpected_cfgs.check-cfg`.
  [#13925](https://github.com/rust-lang/cargo/pull/13925)
- cargo-init: don't assign `target.name` in Cargo.toml if the value can be inferred.
  [#13606](https://github.com/rust-lang/cargo/pull/13606)
- cargo-package: normalize paths in `Cargo.toml`, including replacing `\` with `/`.
  [#13729](https://github.com/rust-lang/cargo/pull/13729)
- cargo-test: recategorize cargo test's `--doc` flag under “Target Selection”.
  [#13756](https://github.com/rust-lang/cargo/pull/13756)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-179-2024-06-13).
