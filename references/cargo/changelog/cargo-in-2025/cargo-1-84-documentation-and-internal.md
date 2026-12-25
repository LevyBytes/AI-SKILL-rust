# Cargo 1.84 (2025-01-09): docs and internal changes

## Documentation

- Clarify the meaning of `--tests` and `--benches` flags.
  [#14675](https://github.com/rust-lang/cargo/pull/14675)
- Clarify tools should only interpret messages with a line starting with `{` as JSON.
  [#14677](https://github.com/rust-lang/cargo/pull/14677)
- Clarify what is and isn't included by `cargo package`
  [#14684](https://github.com/rust-lang/cargo/pull/14684)
- Document official external commands: `cargo-clippy`, `cargo-fmt`, and `cargo-miri`.
  [#14669](https://github.com/rust-lang/cargo/pull/14669)
  [#14805](https://github.com/rust-lang/cargo/pull/14805)
- Enhance documentation on environment variables
  [#14676](https://github.com/rust-lang/cargo/pull/14676)
- Simplify English used in documentations.
  [#14825](https://github.com/rust-lang/cargo/pull/14825)
  [#14829](https://github.com/rust-lang/cargo/pull/14829)
- A new doc page for deprecated and removed commands.
  [#14739](https://github.com/rust-lang/cargo/pull/14739)
- cargo-test-support: Document `Execs` assertions based on port effort
  [#14793](https://github.com/rust-lang/cargo/pull/14793)

## Internal

- 🎉 Migrate `build-rs` crate to the `rust-lang/cargo` repository as an
  intentional artifact of the Cargo team.
  [#14786](https://github.com/rust-lang/cargo/pull/14786)
  [#14817](https://github.com/rust-lang/cargo/pull/14817)
- Enable transfer feature in triagebot
  [#14777](https://github.com/rust-lang/cargo/pull/14777)
- clone-on-write when needed for InternedString
  [#14808](https://github.com/rust-lang/cargo/pull/14808)
- ci: Switch CI from bors to merge queue
  [#14718](https://github.com/rust-lang/cargo/pull/14718)
- ci: make the `lint-docs` job required
  [#14797](https://github.com/rust-lang/cargo/pull/14797)
- ci: Check for clippy `correctness`
  [#14796](https://github.com/rust-lang/cargo/pull/14796)
- ci: Switch matchPackageNames to matchDepNames for renovate
  [#14704](https://github.com/rust-lang/cargo/pull/14704)
- fingerprint: Track the intent for each use of `UnitHash`
  [#14826](https://github.com/rust-lang/cargo/pull/14826)
- fingerprint: Add more metadata to `rustc_fingerprint`.
  [#14761](https://github.com/rust-lang/cargo/pull/14761)
- test: Migrate remaining snapshotting to snapbox
  [#14642](https://github.com/rust-lang/cargo/pull/14642)
  [#14760](https://github.com/rust-lang/cargo/pull/14760)
  [#14781](https://github.com/rust-lang/cargo/pull/14781)
  [#14785](https://github.com/rust-lang/cargo/pull/14785)
  [#14790](https://github.com/rust-lang/cargo/pull/14790)
- Update dependencies.
  [#14668](https://github.com/rust-lang/cargo/pull/14668)
  [#14705](https://github.com/rust-lang/cargo/pull/14705)
  [#14762](https://github.com/rust-lang/cargo/pull/14762)
  [#14766](https://github.com/rust-lang/cargo/pull/14766)
  [#14772](https://github.com/rust-lang/cargo/pull/14772)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
