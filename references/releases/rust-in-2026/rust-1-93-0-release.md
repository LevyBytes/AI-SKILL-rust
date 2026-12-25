# Rust 1.93.0 (2026-01-22)

## Language

- [Stabilize several s390x `vector`-related target features and the `is_s390x_feature_detected!` macro](https://github.com/rust-lang/rust/pull/145656)
- [Stabilize declaration of C-style variadic functions for the `system` ABI](https://github.com/rust-lang/rust/pull/145954)
- [Emit error when using some keyword as a `cfg` predicate](https://github.com/rust-lang/rust/pull/146978)
- [Stabilize `asm_cfg`](https://github.com/rust-lang/rust/pull/147736)
- [During const-evaluation, support copying pointers byte-by-byte](https://github.com/rust-lang/rust/pull/148259)
- [LUB coercions now correctly handle function item types, and functions with differing safeties](https://github.com/rust-lang/rust/pull/148602)
- [Allow `const` items that contain mutable references to `static` (which is *very* unsafe, but not *always* UB)](https://github.com/rust-lang/rust/pull/148746)
- [Add warn-by-default `const_item_interior_mutations` lint to warn against calls which mutate interior mutable `const` items](https://github.com/rust-lang/rust/pull/148407)
- [Add warn-by-default `function_casts_as_integer` lint](https://github.com/rust-lang/rust/pull/141470)

## Compiler

- [Stabilize `-Cjump-tables=bool`](https://github.com/rust-lang/rust/pull/145974). The flag was previously called `-Zno-jump-tables`.

## Platform Support

- [Promote `riscv64a23-unknown-linux-gnu` to Tier 2 (without host tools)](https://github.com/rust-lang/rust/pull/148435)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Stop internally using `specialization` on the `Copy` trait as it is unsound in the presence of lifetime dependent `Copy` implementations. This may result in some performance regressions as some standard library APIs may now call `Clone::clone` instead of performing bitwise copies](https://github.com/rust-lang/rust/pull/135634)
- [Allow the global allocator to use thread-local storage and `std::thread::current()`](https://github.com/rust-lang/rust/pull/144465)
- [Make `BTree::append` not update existing keys when appending an entry which already exists](https://github.com/rust-lang/rust/pull/145628)
- [Don't require `T: RefUnwindSafe` for `vec::IntoIter<T>: UnwindSafe`](https://github.com/rust-lang/rust/pull/145665)

## Stabilized APIs

- [`<[MaybeUninit<T>]>::assume_init_drop`](../../core/primitive-types/slice-type/maybe-uninit/assume-init-ref-mut-and-drop.md#assume_init_drop)
- [`<[MaybeUninit<T>]>::assume_init_ref`](../../core/primitive-types/slice-type/maybe-uninit/assume-init-ref-mut-and-drop.md#assume_init_ref)
- [`<[MaybeUninit<T>]>::assume_init_mut`](../../core/primitive-types/slice-type/maybe-uninit/assume-init-ref-mut-and-drop.md#assume_init_mut)
- [`<[MaybeUninit<T>]>::write_copy_of_slice`](../../core/primitive-types/slice-type/maybe-uninit/write-copy-of-slice.md)
- [`<[MaybeUninit<T>]>::write_clone_of_slice`](../../core/primitive-types/slice-type/maybe-uninit/write-clone-of-slice.md)
- [`String::into_raw_parts`](../../alloc/string/string-struct/conversions/from-raw-parts-and-into-raw-parts.md#into_raw_parts)
- [`Vec::into_raw_parts`](../../alloc/vec/vec-struct/raw-parts/into-raw-parts-and-into-parts.md#into_raw_parts)
- [`<iN>::unchecked_neg`](../../core/primitive-types/integer-types/arithmetic/strict-neg-and-unchecked-neg.md#unchecked_neg)
- [`<iN>::unchecked_shl`](../../core/primitive-types/integer-types/shifts/strict-shl-and-unchecked-shl.md#unchecked_shl)
- [`<iN>::unchecked_shr`](../../core/primitive-types/integer-types/shifts/strict-shr-and-unchecked-shr.md#unchecked_shr)
- [`<uN>::unchecked_shl`](../../core/primitive-types/integer-types/shifts/strict-shl-and-unchecked-shl.md#unchecked_shl)
- [`<uN>::unchecked_shr`](../../core/primitive-types/integer-types/shifts/strict-shr-and-unchecked-shr.md#unchecked_shr)
- [`<[T]>::as_array`](../../core/primitive-types/slice-type/views-and-pointers/as-array-and-as-mut-array.md#as_array)
- [`<[T]>::as_mut_array`](../../core/primitive-types/slice-type/views-and-pointers/as-array-and-as-mut-array.md#as_mut_array)
- [`<*const [T]>::as_array`](../../core/primitive-types/pointer-type/raw-slices-and-arrays/cast-array-as-array-and-as-mut-array.md#as_array)
- [`<*mut [T]>::as_mut_array`](../../core/primitive-types/pointer-type/raw-slices-and-arrays/cast-array-as-array-and-as-mut-array.md#as_mut_array)
- [`VecDeque::pop_front_if`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/pop-front-if-and-pop-back-if.md#pop_front_if)
- [`VecDeque::pop_back_if`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/pop-front-if-and-pop-back-if.md#pop_back_if)
- [`Duration::from_nanos_u128`](../../core/duration-struct/from-nanos-and-from-nanos-u128.md#from_nanos_u128)
- [`char::MAX_LEN_UTF8`](../../core/primitive-types/char-type/utf8-and-utf16/max-len-utf8-and-max-len-utf16.md#max_len_utf8)
- [`char::MAX_LEN_UTF16`](../../core/primitive-types/char-type/utf8-and-utf16/max-len-utf8-and-max-len-utf16.md#max_len_utf16)
- [`std::fmt::from_fn`](../../core/fmt/from-fn.md)
- [`std::fmt::FromFn`](../../core/fmt/from-fn.md)

## Cargo

- [Enable CARGO_CFG_DEBUG_ASSERTIONS in build scripts based on profile](https://github.com/rust-lang/cargo/pull/16160/)
- [In `cargo tree`, support long forms for `--format` variables](https://github.com/rust-lang/cargo/pull/16204/)
- [Add `--workspace` to `cargo clean`](https://github.com/rust-lang/cargo/pull/16263/)

## Rustdoc

- [Remove `#![doc(document_private_items)]`](https://github.com/rust-lang/rust/pull/146495)
- [Include attribute and derive macros in search filters for "macros"](https://github.com/rust-lang/rust/pull/148176)
- [Include extern crates in search filters for `import`](https://github.com/rust-lang/rust/pull/148301)
- [Validate usage of crate-level doc attributes](https://github.com/rust-lang/rust/pull/149197).  This means if any of `html_favicon_url`, `html_logo_url`, `html_playground_url`, `issue_tracker_base_url`, or `html_no_source` either has a missing value, an unexpected value, or a value of the wrong type, rustdoc will emit the deny-by-default lint `rustdoc::invalid_doc_attributes`.

## Compatibility Notes

- [Introduce `pin_v2` into the builtin attributes namespace](https://github.com/rust-lang/rust/pull/139751)
- [Update bundled musl to 1.2.5](https://github.com/rust-lang/rust/pull/142682)
- [On Emscripten, the unwinding ABI used when compiling with `panic=unwind` was changed from the JS exception handling ABI to the wasm exception handling ABI.](https://github.com/rust-lang/rust/pull/147224) If linking C/C++ object files with Rust objects, `-fwasm-exceptions` must be passed to the linker now. On nightly Rust, it is possible to get the old behavior with `-Zwasm-emscripten-eh=false -Zbuild-std`, but it will be removed in a future release.
- The `#[test]` attribute, used to define tests, was previously ignored in various places where it had no meaning (e.g on trait methods or types). Putting the `#[test]` attribute in these places is no longer ignored, and will now result in an error; this may also result in errors when generating rustdoc. [Error when `test` attribute is applied to structs](https://github.com/rust-lang/rust/pull/147841)
- Cargo now sets the `CARGO_CFG_DEBUG_ASSERTIONS` environment variable in more situations. This will cause crates depending on `static-init` versions 1.0.1 to 1.0.3 to fail compilation with "failed to resolve: use of unresolved module or unlinked crate `parking_lot`". See [the linked issue](https://github.com/rust-lang/rust/issues/150646#issuecomment-3718964342) for details.
- [User written types in the `offset_of!` macro are now checked to be well formed.](https://github.com/rust-lang/rust/issues/150465/)
- `cargo publish` no longer emits `.crate` files as a final artifact for user access when the `build.build-dir` config is unset
- [Upgrade the `deref_nullptr` lint from warn-by-default to deny-by-default](https://github.com/rust-lang/rust/pull/148122)
- [Add future-incompatibility warning for `...` function parameters without a pattern outside of `extern` blocks](https://github.com/rust-lang/rust/pull/143619)
- [Introduce future-compatibility warning for `repr(C)` enums whose discriminant values do not fit into a `c_int` or `c_uint`](https://github.com/rust-lang/rust/pull/147017)
- [Introduce future-compatibility warning against ignoring `repr(C)` types as part of `repr(transparent)`](https://github.com/rust-lang/rust/pull/147185)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
