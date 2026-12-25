# Cargo 1.89 (2025-08-07): new features and changes

[873a0649...rust-1.89.0](https://github.com/rust-lang/cargo/compare/873a0649...rust-1.89.0)

## Added

- Add `*` and `?` pattern support for SSH known hosts matching.
  [#15508](https://github.com/rust-lang/cargo/pull/15508)
- Stabilize doctest-xcompile. Doctests will now automatically be tested when cross-compiling to a target that is different from the host, just like other tests.
  [#15462](https://github.com/rust-lang/cargo/pull/15462)

## Changed

- ❗️ `cargo fix` and `cargo clippy --fix` now run only on the default Cargo
  targets by default, matching the behavior of `cargo check`. To run on all
  Cargo targets, use the `--all-targets` flag. This change aligns the behavior
  with other commands. Edition flags like `--edition` and `--edition-idioms`
  remain implying `--all-targets` by default.
  [#15192](https://github.com/rust-lang/cargo/pull/15192)
- Respect `Retry-After` header for HTTP 429 responses when talking to registries.
  [#15463](https://github.com/rust-lang/cargo/pull/15463)
- Improved error message for the `CRATE[@<VER>]` argument prefixed with `v`.
  [#15484](https://github.com/rust-lang/cargo/pull/15484)
- Improved error message for the `CRATE[@<VER>]` argument with invalid package
  name characters.
  [#15441](https://github.com/rust-lang/cargo/pull/15441)
- cargo-add: suggest similarly named features
  [#15438](https://github.com/rust-lang/cargo/pull/15438)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-189-2025-08-07).
