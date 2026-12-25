# Rust 1.94.0 (2026-03-05)

## Language

- [Impls and impl items inherit `dead_code` lint level of the corresponding traits and trait items](https://github.com/rust-lang/rust/pull/144113)
- [Stabilize additional 29 RISC-V target features including large portions of the RVA22U64 / RVA23U64 profiles](https://github.com/rust-lang/rust/pull/145948)
- [Add warn-by-default `unused_visibilities` lint for visibility on `const _` declarations](https://github.com/rust-lang/rust/pull/147136)
- [Update to Unicode 17](https://github.com/rust-lang/rust/pull/148321)
- [Avoid incorrect lifetime errors for closures](https://github.com/rust-lang/rust/pull/148329)

## Platform Support

- [Add `riscv64im-unknown-none-elf` as a tier 3 target](https://github.com/rust-lang/rust/pull/148790)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Relax `T: Ord` bound for some `BinaryHeap<T>` methods.](https://github.com/rust-lang/rust/pull/149408)

## Stabilized APIs

- [`<[T]>::array_windows`](../../core/primitive-types/slice-type/chunks-and-windows/windows-and-array-windows.md#array_windows)
- [`<[T]>::element_offset`](../../core/primitive-types/slice-type/searching/element-offset.md)
- [`LazyCell::get`](../../core/cell/lazy-cell-struct/get-and-get-mut.md#get)
- [`LazyCell::get_mut`](../../core/cell/lazy-cell-struct/get-and-get-mut.md#get_mut)
- [`LazyCell::force_mut`](../../core/cell/lazy-cell-struct/force-and-force-mut.md#force_mut)
- [`LazyLock::get`](../../std/sync/lazy-lock-struct/get-and-get-mut.md#get)
- [`LazyLock::get_mut`](../../std/sync/lazy-lock-struct/get-and-get-mut.md#get_mut)
- [`LazyLock::force_mut`](../../std/sync/lazy-lock-struct/force-mut-and-deref-mut.md#force_mut)
- [`impl TryFrom<char> for usize`](../../core/convert/try-from-trait.md)
- [`std::iter::Peekable::next_if_map`](../../core/iter/adapter-types/peekable-struct/next-if-map-and-next-if-map-mut.md)
- [`std::iter::Peekable::next_if_map_mut`](../../core/iter/adapter-types/peekable-struct/next-if-map-and-next-if-map-mut.md#next_if_map_mut)
- [x86 `avx512fp16` intrinsics](https://github.com/rust-lang/rust/issues/127213)
  (excluding those that depend directly on the unstable `f16` type)
- [AArch64 NEON fp16 intrinsics](https://github.com/rust-lang/rust/issues/136306)
  (excluding those that depend directly on the unstable `f16` type)
- [`f32::consts::EULER_GAMMA`](../../core/f32/consts/euler-gamma.md)
- [`f64::consts::EULER_GAMMA`](../../core/f64/consts/euler-gamma.md)
- [`f32::consts::GOLDEN_RATIO`](../../core/f32/consts/golden-ratio.md)
- [`f64::consts::GOLDEN_RATIO`](../../core/f64/consts/golden-ratio.md)

These previously stable APIs are now stable in const contexts:

- [`f32::mul_add`](../../std/primitive-types/float-types/mul-add.md)
- [`f64::mul_add`](../../std/primitive-types/float-types/mul-add.md)

## Cargo

- Stabilize the config include key. The top-level include config key allows loading additional config files, enabling better organization, sharing, and management of Cargo configurations across projects and environments. [docs](../../cargo/cargo-reference/configuration/include-extra-files.md) [#16284](https://github.com/rust-lang/cargo/pull/16284)
- Stabilize the pubtime field in registry index. This records when a crate version was published and enables time-based dependency resolution in the future. Note that crates.io will gradually backfill existing packages when a new version is published. Not all crates have pubtime yet. [#16369](https://github.com/rust-lang/cargo/pull/16369) [#16372](https://github.com/rust-lang/cargo/pull/16372)
- Cargo now parses [TOML v1.1](https://toml.io/en/v1.1.0) for manifests and configuration files. Note that using these features in Cargo.toml will raise your development MSRV, but the published manifest remains compatible with older parsers. [#16415](https://github.com/rust-lang/cargo/pull/16415)
- [Make `CARGO_BIN_EXE_<crate>` available at runtime ](https://github.com/rust-lang/cargo/pull/16421/)

## Compatibility Notes

- [Forbid freely casting lifetime bounds of `dyn`-types](https://github.com/rust-lang/rust/pull/136776)
- [Make closure capturing have consistent and correct behaviour around patterns](https://github.com/rust-lang/rust/pull/138961)
  Some finer details of how precise closure captures get affected by pattern matching have been changed. In some cases, this can cause a non-move closure that was previously capturing an entire variable by move, to now capture only part of that variable by move, and other parts by borrow. This can cause the borrow checker to complain where it previously didn't, or cause `Drop` to run at a different point in time.
- [Standard library macros are now imported via prelude, not via injected `#[macro_use]`](https://github.com/rust-lang/rust/pull/139493)
  This will raise an error if macros of the same name are glob imported.
  For example if a crate defines their own `matches` macro and then glob imports that,
  it's now ambiguous whether the custom or standard library `matches` is meant and
  an explicit import of the name is required to resolve the ambiguity.
  One exception is `core::panic` and `std::panic`, if their import is ambiguous
  a new warning ([`ambiguous_panic_imports`](https://github.com/rust-lang/rust/issues/147319)) is raised.
  This may raise a new warning ([`ambiguous_panic_imports`](https://github.com/rust-lang/rust/issues/147319)) on `#![no_std]` code glob importing the std crate.
  Both `core::panic!` and `std::panic!` are then in scope and which is used is ambiguous.
- [Don't strip shebang in expression-context `include!(…)`s](https://github.com/rust-lang/rust/pull/146377)
  This can cause previously working includes to no longer compile if they included files which started with a shebang.
- [Ambiguous glob reexports are now also visible cross-crate](https://github.com/rust-lang/rust/pull/147984)
  This unifies behavior between local and cross-crate errors on these exports, which may introduce new ambiguity errors.
- [Don't normalize where-clauses before checking well-formedness](https://github.com/rust-lang/rust/pull/148477)
- [Introduce a future compatibility warning on codegen attributes on body-free trait methods](https://github.com/rust-lang/rust/pull/148756)
  These attributes currently have no effect in this position.
- [On Windows `std::time::SystemTime::checked_sub_duration` will return `None` for times before the Windows epoch (1/1/1601)](https://github.com/rust-lang/rust/pull/148825)
- [Lifetime identifiers such as `'a` are now NFC normalized](https://github.com/rust-lang/rust/pull/149192).
- [Overhaul filename handling for cross-compiler consistency](https://github.com/rust-lang/rust/pull/149709)
  Any paths emitted by compiler now always respect the relative-ness of the paths and `--remap-path-prefix` given originally.
  One side-effect of this change is that paths emitted for local crates in Cargo (path dependencies and workspace members) are no longer absolute but relative when emitted as part of a diagnostic in a downstream crate.

## Internal Changes

[Internal changes improve performance, not public interfaces](../rust-in-2022/rust-1-65-0-release.md#internal-changes).

- [Switch to `annotate-snippets` for error emission](https://github.com/rust-lang/rust/pull/150032)
  This should preserve mostly the same outputs in rustc error messages.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
