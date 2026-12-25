# Cargo 1.83 (2024-11-28): docs and internal changes

## Documentation

- 🎉 New chapter about the uses, support expectations, and management of
  `package.rust-version` a.k.a MSRV.
  ([docs](../../cargo-reference/the-manifest-format/rust-version/field-and-its-uses.md))
  [#14619](https://github.com/rust-lang/cargo/pull/14619)
  [#14636](https://github.com/rust-lang/cargo/pull/14636)
- Clarify `target.'cfg(...)'` doesn't respect cfg from build script
  [#14312](https://github.com/rust-lang/cargo/pull/14312)
- Clarify `[[bin]]` target auto-discovery can be `src/main.rs` and/or in `src/bin/`
  [#14515](https://github.com/rust-lang/cargo/pull/14515)
- Disambiguate the use of 'target' in the feature resolver v2 doc.
  [#14540](https://github.com/rust-lang/cargo/pull/14540)
- Make `--config <PATH>` more prominent
  [#14631](https://github.com/rust-lang/cargo/pull/14631)
- Minor re-grouping of pages.
  [#14620](https://github.com/rust-lang/cargo/pull/14620)
- contrib: Update docs for how cargo is published
  [#14539](https://github.com/rust-lang/cargo/pull/14539)
- contrib: Declare support level for each crate in Cargo's Charter / crate docs
  [#14600](https://github.com/rust-lang/cargo/pull/14600)
- contrib: Declare new Intentional Artifacts as 'small' changes
  [#14599](https://github.com/rust-lang/cargo/pull/14599)

## Internal

- Cleanup duplicated check-cfg lint logic
  [#14567](https://github.com/rust-lang/cargo/pull/14567)
- Fix elided lifetime due to nightly rustc changes
  [#14487](https://github.com/rust-lang/cargo/pull/14487)
- Improved error reporting when a feature is not found in `activated_features`.
  [#14647](https://github.com/rust-lang/cargo/pull/14647)
- cargo-info: Use the `shell.note` to print the note
  [#14554](https://github.com/rust-lang/cargo/pull/14554)
- ci: bump CI tools
  [#14503](https://github.com/rust-lang/cargo/pull/14503)
  [#14628](https://github.com/rust-lang/cargo/pull/14628)
- perf: zero-copy deserialization for compiler messages when possible
  [#14608](https://github.com/rust-lang/cargo/pull/14608)
- resolver: Add more SAT resolver tests
  [#14583](https://github.com/rust-lang/cargo/pull/14583)
  [#14614](https://github.com/rust-lang/cargo/pull/14614)
- test: Migrated more tests to snapbox
  [#14576](https://github.com/rust-lang/cargo/pull/14576)
  [#14577](https://github.com/rust-lang/cargo/pull/14577)
- Update dependencies.
  [#14475](https://github.com/rust-lang/cargo/pull/14475)
  [#14478](https://github.com/rust-lang/cargo/pull/14478)
  [#14489](https://github.com/rust-lang/cargo/pull/14489)
  [#14607](https://github.com/rust-lang/cargo/pull/14607)
  [#14624](https://github.com/rust-lang/cargo/pull/14624)
  [#14632](https://github.com/rust-lang/cargo/pull/14632)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
