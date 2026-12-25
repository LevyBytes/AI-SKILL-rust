# Rust 1.54.0 (2021-07-29)

## Language

- [You can now use macros for values in some built-in attributes.](https://github.com/rust-lang/rust/pull/83366)
  This primarily allows you to call macros within the `#[doc]` attribute. For
  example, to include external documentation in your crate, you can now write
  the following:
  ```rust
  #![doc = include_str!("README.md")]
  ```

- [You can now cast between unsized slice types (and types which contain
  unsized slices) in `const fn`.](https://github.com/rust-lang/rust/pull/85078)
- [You can now use multiple generic lifetimes with `impl Trait` where the
   lifetimes don't explicitly outlive another.](https://github.com/rust-lang/rust/pull/84701) In code this means
   that you can now have `impl Trait<'a, 'b>` where as before you could
   only have `impl Trait<'a, 'b> where 'b: 'a`.

## Compiler

- [Rustc will now search for custom JSON targets in
  `/lib/rustlib/<target-triple>/target.json` where `/` is the "sysroot"
  directory.](https://github.com/rust-lang/rust/pull/83800) You can find your sysroot directory by running
  `rustc --print sysroot`.
- [Added `wasm` as a `target_family` for WebAssembly platforms.](https://github.com/rust-lang/rust/pull/84072)
- [You can now use `#[target_feature]` on safe functions when targeting
  WebAssembly platforms.](https://github.com/rust-lang/rust/pull/84988)
- [Improved debugger output for enums on Windows MSVC platforms.](https://github.com/rust-lang/rust/pull/85292)
- [Added tier 3\* support for `bpfel-unknown-none`
   and `bpfeb-unknown-none`.](https://github.com/rust-lang/rust/pull/79608)
- [`-Zmutable-noalias=yes`](https://github.com/rust-lang/rust/pull/82834) is enabled by default when using LLVM 12 or above.

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Libraries

- [`panic::panic_any` will now `#[track_caller]`.](https://github.com/rust-lang/rust/pull/85745)
- [Added `OutOfMemory` as a variant of `io::ErrorKind`.](https://github.com/rust-lang/rust/pull/84744)
- [ `proc_macro::Literal` now implements `FromStr`.](https://github.com/rust-lang/rust/pull/84717)
- [The implementations of vendor intrinsics in core::arch have been
   significantly refactored.](https://github.com/rust-lang/rust/pull/83278) The main user-visible changes are
   a 50% reduction in the size of libcore.rlib and stricter validation
   of constant operands passed to intrinsics. The latter is technically
   a breaking change, but allows Rust to more closely match the C vendor
   intrinsics API.

## Stabilized APIs

- [`BTreeMap::into_keys`](../../alloc/collections/btree-map/btree-map-struct/keys-and-into-keys.md#into_keys)
- [`BTreeMap::into_values`](../../alloc/collections/btree-map/btree-map-struct/values-values-mut-and-into-values.md#into_values)
- [`HashMap::into_keys`](../../std/collections/hash-map/hash-map-struct/keys-and-into-keys.md#into_keys)
- [`HashMap::into_values`](../../std/collections/hash-map/hash-map-struct/values-and-into-values.md#into_values)
- [`arch::wasm32`](../../core/arch/wasm32/wasm32-module.md)
- [`VecDeque::binary_search`](../../alloc/collections/vec-deque/vec-deque-struct/searching/binary-search.md)
- [`VecDeque::binary_search_by`](../../alloc/collections/vec-deque/vec-deque-struct/searching/binary-search-by-and-binary-search-by-key.md#binary_search_by)
- [`VecDeque::binary_search_by_key`](../../alloc/collections/vec-deque/vec-deque-struct/searching/binary-search-by-and-binary-search-by-key.md#binary_search_by_key)
- [`VecDeque::partition_point`](../../alloc/collections/vec-deque/vec-deque-struct/searching/partition-point.md)

## Cargo

- [Added the `--prune <spec>` option to `cargo-tree` to remove a package from
  the dependency graph.](https://github.com/rust-lang/cargo/pull/9520)
- [Added the `--depth` option to `cargo-tree` to print only to a certain depth
  in the tree ](https://github.com/rust-lang/cargo/pull/9499)
- [Added the `no-proc-macro` value to `cargo-tree --edges` to hide procedural
  macro dependencies.](https://github.com/rust-lang/cargo/pull/9488)
- [A new environment variable named `CARGO_TARGET_TMPDIR` is available.](https://github.com/rust-lang/cargo/pull/9375)
  This variable points to a directory that integration tests and benches
  can use as a "scratchpad" for testing filesystem operations.

## Compatibility Notes

- [Mixing Option and Result via `?` is no longer permitted in closures for inferred types.](https://github.com/rust-lang/rust/issues/86831)
- [Previously unsound code is no longer permitted where different constructors in branches
  could require different lifetimes.](https://github.com/rust-lang/rust/issues/85574)
- As previously mentioned the [`std::arch` intrinsics now uses stricter const checking](https://github.com/rust-lang/rust/pull/83278)
  than before and may reject some previously accepted code.
- [`i128` multiplication on Cortex M0+ platforms currently unconditionally causes overflow
   when compiled with `codegen-units = 1`.](https://github.com/rust-lang/rust/issues/86063)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
