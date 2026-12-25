# Rust 1.77.0 (2024-03-21)

## Language

- [Reveal opaque types within the defining body for exhaustiveness checking.](https://github.com/rust-lang/rust/pull/116821/)
- [Stabilize C-string literals.](https://github.com/rust-lang/rust/pull/117472/)
- [Stabilize THIR unsafeck.](https://github.com/rust-lang/rust/pull/117673/)
- [Add lint `static_mut_refs` to warn on references to mutable statics.](https://github.com/rust-lang/rust/pull/117556/)
- [Support async recursive calls (as long as they have indirection).](https://github.com/rust-lang/rust/pull/117703/)
- [Undeprecate lint `unstable_features` and make use of it in the compiler.](https://github.com/rust-lang/rust/pull/118639/)
- [Make inductive cycles in coherence ambiguous always.](https://github.com/rust-lang/rust/pull/118649/)
- [Get rid of type-driven traversal in const-eval interning](https://github.com/rust-lang/rust/pull/119044/),
  only as a [future compatibility lint](https://github.com/rust-lang/rust/pull/122204) for now.
- [Deny braced macro invocations in let-else.](https://github.com/rust-lang/rust/pull/119062/)

## Compiler

- [Include lint `soft_unstable` in future breakage reports.](https://github.com/rust-lang/rust/pull/116274/)
- [Make `i128` and `u128` 16-byte aligned on x86-based targets.](https://github.com/rust-lang/rust/pull/116672/)
- [Use `--verbose` in diagnostic output.](https://github.com/rust-lang/rust/pull/119129/)
- [Improve spacing between printed tokens.](https://github.com/rust-lang/rust/pull/120227/)
- [Merge the `unused_tuple_struct_fields` lint into `dead_code`.](https://github.com/rust-lang/rust/pull/118297/)
- [Error on incorrect implied bounds in well-formedness check](https://github.com/rust-lang/rust/pull/118553/),
  with a temporary exception for Bevy.
- [Fix coverage instrumentation/reports for non-ASCII source code.](https://github.com/rust-lang/rust/pull/119033/)
- [Fix `fn`/`const` items implied bounds and well-formedness check.](https://github.com/rust-lang/rust/pull/120019/)
- [Promote `riscv32{im|imafc}-unknown-none-elf` targets to tier 2.](https://github.com/rust-lang/rust/pull/118704/)
- Add several new tier 3 targets:
  - [`aarch64-unknown-illumos`](https://github.com/rust-lang/rust/pull/112936/)
  - [`hexagon-unknown-none-elf`](https://github.com/rust-lang/rust/pull/117601/)
  - [`riscv32imafc-esp-espidf`](https://github.com/rust-lang/rust/pull/119738/)
  - [`riscv32im-risc0-zkvm-elf`](https://github.com/rust-lang/rust/pull/117958/)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Implement `From<&[T; N]>` for `Cow<[T]>`.](https://github.com/rust-lang/rust/pull/113489/)
- [Remove special-case handling of `vec.split_off(0)`.](https://github.com/rust-lang/rust/pull/119917/)

## Stabilized APIs

- [`array::each_ref`](../../core/primitive-types/array-type/each-ref-and-each-mut.md#each_ref)
- [`array::each_mut`](../../core/primitive-types/array-type/each-ref-and-each-mut.md#each_mut)
- [`core::net`](../../core/net/net-module-and-addr-parse-error.md)
- [`f32::round_ties_even`](../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even)
- [`f64::round_ties_even`](../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even)
- [`mem::offset_of!`](../../core/mem/offset-of-macro.md)
- [`slice::first_chunk`](../../core/primitive-types/slice-type/element-access/first-chunk-and-first-chunk-mut.md#first_chunk)
- [`slice::first_chunk_mut`](../../core/primitive-types/slice-type/element-access/first-chunk-and-first-chunk-mut.md#first_chunk_mut)
- [`slice::split_first_chunk`](../../core/primitive-types/slice-type/splitting/split-first-chunk-and-split-first-chunk-mut.md#split_first_chunk)
- [`slice::split_first_chunk_mut`](../../core/primitive-types/slice-type/splitting/split-first-chunk-and-split-first-chunk-mut.md#split_first_chunk_mut)
- [`slice::last_chunk`](../../core/primitive-types/slice-type/element-access/last-chunk-and-last-chunk-mut.md#last_chunk)
- [`slice::last_chunk_mut`](../../core/primitive-types/slice-type/element-access/last-chunk-and-last-chunk-mut.md#last_chunk_mut)
- [`slice::split_last_chunk`](../../core/primitive-types/slice-type/splitting/split-last-chunk-and-split-last-chunk-mut.md#split_last_chunk)
- [`slice::split_last_chunk_mut`](../../core/primitive-types/slice-type/splitting/split-last-chunk-and-split-last-chunk-mut.md#split_last_chunk_mut)
- [`slice::chunk_by`](../../core/primitive-types/slice-type/chunks-and-windows/chunk-by-and-chunk-by-mut.md#chunk_by)
- [`slice::chunk_by_mut`](../../core/primitive-types/slice-type/chunks-and-windows/chunk-by-and-chunk-by-mut.md#chunk_by_mut)
- [`Bound::map`](../../core/ops/ranges/bound-enum/map.md)
- [`File::create_new`](../../std/fs/file-struct/create-new.md)
- [`Mutex::clear_poison`](../../std/sync/poison/mutex-struct/is-poisoned-and-clear-poison.md#clear_poison)
- [`RwLock::clear_poison`](../../std/sync/poison/rw-lock-struct/is-poisoned-and-clear-poison.md#clear_poison)

## Cargo

- [Extend the build directive syntax with `cargo::`.](https://github.com/rust-lang/cargo/pull/12201/)
- [Stabilize metadata `id` format as `PackageIDSpec`.](https://github.com/rust-lang/cargo/pull/12914/)
- [Pull out `cargo-util-schemas` as a crate.](https://github.com/rust-lang/cargo/pull/13178/)
- [Strip all debuginfo when debuginfo is not requested.](https://github.com/rust-lang/cargo/pull/13257/)
- [Inherit jobserver from env for all kinds of runners.](https://github.com/rust-lang/cargo/pull/12776/)
- [Deprecate rustc plugin support in cargo.](https://github.com/rust-lang/cargo/pull/13248/)

## Rustdoc

- [Allows links in markdown headings.](https://github.com/rust-lang/rust/pull/117662/)
- [Search for tuples and unit by type with `()`.](https://github.com/rust-lang/rust/pull/118194/)
- [Clean up the source sidebar's hide button.](https://github.com/rust-lang/rust/pull/119066/)
- [Prevent JS injection from `localStorage`.](https://github.com/rust-lang/rust/pull/120250/)

## Misc

- [Recommend version-sorting for all sorting in style guide.](https://github.com/rust-lang/rust/pull/115046/)

## Internal Changes

[Internal changes improve performance, not public interfaces](../rust-in-2022/rust-1-65-0-release.md#internal-changes).

- [Add more weirdness to `weird-exprs.rs`.](https://github.com/rust-lang/rust/pull/119028/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
