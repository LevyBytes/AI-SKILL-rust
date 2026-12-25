# Cargo 1.81 (2024-09-05): docs and internal changes

## Documentation

- Clarify `CARGO_CFG_TARGET_FAMILY` is multi-valued.
  [#14165](https://github.com/rust-lang/cargo/pull/14165)
- Document `CARGO_CFG_TARGET_ABI`
  [#14164](https://github.com/rust-lang/cargo/pull/14164)
- Document MSRV for each manifest field and build script invocations.
  [#14224](https://github.com/rust-lang/cargo/pull/14224)
- Remove duplicate `strip` section.
  [#14146](https://github.com/rust-lang/cargo/pull/14146)
- Update summary of Cargo configuration to include missing keys.
  [#14145](https://github.com/rust-lang/cargo/pull/14145)
- Update index of Cargo documentation.
  [#14228](https://github.com/rust-lang/cargo/pull/14228)
- Don't mention non-existent `workspace.badges` field.
  [#14042](https://github.com/rust-lang/cargo/pull/14042)
- contrib: Suggest atomic commits with separate test commits.
  [#14014](https://github.com/rust-lang/cargo/pull/14014)
- contrib: Document how to write an RFC for Cargo.
  [#14222](https://github.com/rust-lang/cargo/pull/14222)
- contrib: Improve triage instructions
  [#14052](https://github.com/rust-lang/cargo/pull/14052)

## Internal

- cargo-package: Change verification order during packaging.
  [#14074](https://github.com/rust-lang/cargo/pull/14074)
- ci: Add workflow to publish Cargo automatically
  [#14202](https://github.com/rust-lang/cargo/pull/14202)
- ci: bump CI tools
  [#14062](https://github.com/rust-lang/cargo/pull/14062)
  [#14257](https://github.com/rust-lang/cargo/pull/14257)
- registry: Add local registry overlays.
  [#13926](https://github.com/rust-lang/cargo/pull/13926)
- registry: move `get_source_id` out of registry
  [#14218](https://github.com/rust-lang/cargo/pull/14218)
- resolver: Simplify checking for dependency cycles
  [#14089](https://github.com/rust-lang/cargo/pull/14089)
- rustfix: Add `CodeFix::apply_solution` and impl `Clone`
  [#14092](https://github.com/rust-lang/cargo/pull/14092)
- source: Clean up after `PathSource`/`RecursivePathSource` split
  [#14169](https://github.com/rust-lang/cargo/pull/14169)
  [#14231](https://github.com/rust-lang/cargo/pull/14231)
- Remove the temporary `__CARGO_GITOXIDE_DISABLE_LIST_FILES` environment variable.
  [#14036](https://github.com/rust-lang/cargo/pull/14036)
- Simplify checking feature syntax
  [#14106](https://github.com/rust-lang/cargo/pull/14106)
- Dont make new constant `InternedString` in hot path
  [#14211](https://github.com/rust-lang/cargo/pull/14211)
- Use `std::fs::absolute` instead of reimplementing it
  [#14075](https://github.com/rust-lang/cargo/pull/14075)
- Remove unnecessary feature activations from cargo.
  [#14122](https://github.com/rust-lang/cargo/pull/14122)
  [#14160](https://github.com/rust-lang/cargo/pull/14160)
- Revert #13630 as rustc ignores `-C strip` on MSVC.
  [#14061](https://github.com/rust-lang/cargo/pull/14061)
- test: Allow `unexpected_builtin_cfgs` lint in `user_specific_cfgs` test
  [#14153](https://github.com/rust-lang/cargo/pull/14153)
- test: Add cargo_test to test-support prelude
  [#14243](https://github.com/rust-lang/cargo/pull/14243)
- test: migrate Cargo testsuite to `snapbox`.
  For the complete list of migration pull requests,
  see [#14039](https://github.com/rust-lang/cargo/issues/14039#issuecomment-2158974033)
- Updated to `gix` 0.64.0
  [#14431](https://github.com/rust-lang/cargo/pull/14431)
- Update dependencies.
  [#13995](https://github.com/rust-lang/cargo/pull/13995)
  [#13998](https://github.com/rust-lang/cargo/pull/13998)
  [#14037](https://github.com/rust-lang/cargo/pull/14037)
  [#14063](https://github.com/rust-lang/cargo/pull/14063)
  [#14067](https://github.com/rust-lang/cargo/pull/14067)
  [#14174](https://github.com/rust-lang/cargo/pull/14174)
  [#14186](https://github.com/rust-lang/cargo/pull/14186)
  [#14254](https://github.com/rust-lang/cargo/pull/14254)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
