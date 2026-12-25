# Rust 1.100.0 (2026-11-12): Language, Compiler and Platform Support

## Language

- [Stabilize never type](https://github.com/rust-lang/rust/pull/155499)
- [Lint against repeated `#[repr(..)]` attributes](https://github.com/rust-lang/rust/pull/157036)
- [Stabilize `extern "custom"`](https://github.com/rust-lang/rust/pull/158504)
- [Extend `dropping_references`, `dropping_copy_types` and `undropped_manually_drops` lints to `drop_in_place`](https://github.com/rust-lang/rust/pull/160229)
- [`unfulfilled_lint_expectations` no longer fires on `#[expect(dead_code)]` inside code that is covered by a dead parent's diagnostic](https://github.com/rust-lang/rust/pull/161005)
- [Turn the error for `repr(align)` fields in a `repr(packed)` type into a deny-by-default lint `aligned_fields_in_packed`](https://github.com/rust-lang/rust/pull/162160)
- [volatile: allow accesses to non-AM memory to trap](https://github.com/rust-lang/rust/pull/160564/)

## Compiler

- [Stabilize `-Cprofile-sample-use`](https://github.com/rust-lang/rust/pull/155942)
- [Enable next solver by default in orphanck](https://github.com/rust-lang/rust/pull/160668)

## Platform Support

- [`i686-pc-windows-gnu` is now a tier 2 without host tools target](https://github.com/rust-lang/rust/pull/161681)
- [Promote `wasm32-wasip3` to Tier 2](https://github.com/rust-lang/rust/pull/161940)
- [Add new Tier 3 target `powerpc64-sony-ps3`](https://github.com/rust-lang/rust/pull/162072)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
