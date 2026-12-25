# Rust 1.88.0 (2025-06-26)

## Language

- [Stabilize `#![feature(let_chains)]` in the 2024 edition.](https://github.com/rust-lang/rust/pull/132833)
  This feature allows `&&`-chaining `let` statements inside `if` and `while`, allowing intermixture with boolean expressions. The patterns inside the `let` sub-expressions can be irrefutable or refutable.
- [Stabilize `#![feature(naked_functions)]`.](https://github.com/rust-lang/rust/pull/134213)
  Naked functions allow writing functions with no compiler-generated epilogue and prologue, allowing full control over the generated assembly for a particular function.
- [Stabilize `#![feature(cfg_boolean_literals)]`.](https://github.com/rust-lang/rust/pull/138632)
  This allows using boolean literals as `cfg` predicates, e.g. `#[cfg(true)]` and `#[cfg(false)]`.
- [Fully de-stabilize the `#[bench]` attribute](https://github.com/rust-lang/rust/pull/134273). Usage of `#[bench]` without `#![feature(custom_test_frameworks)]` already triggered a deny-by-default future-incompatibility lint since Rust 1.77, but will now become a hard error.
- [Add warn-by-default `dangerous_implicit_autorefs` lint against implicit autoref of raw pointer dereference.](https://github.com/rust-lang/rust/pull/123239)
  The lint [will be bumped to deny-by-default](https://github.com/rust-lang/rust/pull/141661) in the next version of Rust.
- [Add `invalid_null_arguments` lint to prevent invalid usage of null pointers.](https://github.com/rust-lang/rust/pull/119220)
  This lint is uplifted from `clippy::invalid_null_ptr_usage`.
- [Change trait impl candidate preference for builtin impls and trivial where-clauses.](https://github.com/rust-lang/rust/pull/138176)
- [Check types of generic const parameter defaults](https://github.com/rust-lang/rust/pull/139646)

## Compiler

- [Stabilize `-Cdwarf-version` for selecting the version of DWARF debug information to generate.](https://github.com/rust-lang/rust/pull/136926)

## Platform Support

- [Demote `i686-pc-windows-gnu` to Tier 2.](https://blog.rust-lang.org/2025/05/26/demoting-i686-pc-windows-gnu/)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Remove backticks from `#[should_panic]` test failure message.](https://github.com/rust-lang/rust/pull/136160)
- [Guarantee that `[T; N]::from_fn` is generated in order of increasing indices.](https://github.com/rust-lang/rust/pull/139099), for those passing it a stateful closure.
- [The libtest flag `--nocapture` is deprecated in favor of the more consistent `--no-capture` flag.](https://github.com/rust-lang/rust/pull/139224)
- [Guarantee that `{float}::NAN` is a quiet NaN.](https://github.com/rust-lang/rust/pull/139483)

## Stabilized APIs

- [`Cell::update`](../../core/cell/cell-struct/get-set-and-update.md#update)
- [`impl Default for *const T`](../../core/primitive-types/pointer-type/pointer-type.md)
- [`impl Default for *mut T`](../../core/primitive-types/pointer-type/pointer-type.md)
- [`HashMap::extract_if`](../../std/collections/hash-map/hash-map-struct/retain-and-extract-if.md#extract_if)
- [`HashSet::extract_if`](../../std/collections/hash-set/hash-set-struct/retain-and-extract-if.md#extract_if)
- [`hint::select_unpredictable`](../../core/hint/select-unpredictable-function.md)
- [`proc_macro::Span::line`](../../compiler-crates/proc-macro/span-struct/position-start-end-line-column-and-join.md#line)
- [`proc_macro::Span::column`](../../compiler-crates/proc-macro/span-struct/position-start-end-line-column-and-join.md#column)
- [`proc_macro::Span::start`](../../compiler-crates/proc-macro/span-struct/position-start-end-line-column-and-join.md#start)
- [`proc_macro::Span::end`](../../compiler-crates/proc-macro/span-struct/position-start-end-line-column-and-join.md#end)
- [`proc_macro::Span::file`](../../compiler-crates/proc-macro/span-struct/origin-file-source-text-and-parent.md#file)
- [`proc_macro::Span::local_file`](../../compiler-crates/proc-macro/span-struct/origin-file-source-text-and-parent.md#local_file)
- [`<[T]>::as_chunks`](../../core/primitive-types/slice-type/chunks-and-windows/as-chunks-and-as-chunks-mut.md#as_chunks)
- [`<[T]>::as_chunks_mut`](../../core/primitive-types/slice-type/chunks-and-windows/as-chunks-and-as-chunks-mut.md#as_chunks_mut)
- [`<[T]>::as_chunks_unchecked`](../../core/primitive-types/slice-type/chunks-and-windows/as-chunks-unchecked-and-as-chunks-unchecked-mut.md#as_chunks_unchecked)
- [`<[T]>::as_chunks_unchecked_mut`](../../core/primitive-types/slice-type/chunks-and-windows/as-chunks-unchecked-and-as-chunks-unchecked-mut.md#as_chunks_unchecked_mut)
- [`<[T]>::as_rchunks`](../../core/primitive-types/slice-type/chunks-and-windows/as-rchunks-and-as-rchunks-mut.md#as_rchunks)
- [`<[T]>::as_rchunks_mut`](../../core/primitive-types/slice-type/chunks-and-windows/as-rchunks-and-as-rchunks-mut.md#as_rchunks_mut)
- [`mod ffi::c_str`](../../std/ffi/c-str-module.md)

These previously stable APIs are now stable in const contexts:

- [`NonNull<T>::replace`](../../core/ptr/non-null-struct/replace-and-swap.md#replace)
- [`<*mut T>::replace`](../../core/primitive-types/pointer-type/reading-and-writing/replace-and-swap.md#replace)
- [`std::ptr::swap_nonoverlapping`](../../core/ptr/swap-nonoverlapping-function.md)
- [`Cell::replace`](../../core/cell/cell-struct/replace-and-take.md#replace)
- [`Cell::get`](../../core/cell/cell-struct/get-set-and-update.md#get)
- [`Cell::get_mut`](../../core/cell/cell-struct/get-mut.md)
- [`Cell::from_mut`](../../core/cell/cell-struct/from-mut.md)
- [`Cell::as_slice_of_cells`](../../core/cell/cell-struct/as-slice-of-cells-and-as-array-of-cells.md#as_slice_of_cells)

## Cargo

- [Stabilize automatic garbage collection.](https://github.com/rust-lang/cargo/pull/14287/)
- [use `zlib-rs` for gzip compression in rust code](https://github.com/rust-lang/cargo/pull/15417/)

## Rustdoc

- [Doctests can be ignored based on target names using `ignore-*` attributes.](https://github.com/rust-lang/rust/pull/137096)
- [Stabilize the `--test-runtool` and `--test-runtool-arg` CLI options to specify a program (like qemu) and its arguments to run a doctest.](https://github.com/rust-lang/rust/pull/137096)

## Compatibility Notes

- [Finish changing the internal representation of pasted tokens](https://github.com/rust-lang/rust/pull/124141). Certain invalid declarative macros that were previously accepted in obscure circumstances are now correctly rejected by the compiler. Use of a `tt` fragment specifier can often fix these macros.
- [Fully de-stabilize the `#[bench]` attribute](https://github.com/rust-lang/rust/pull/134273). Usage of `#[bench]` without `#![feature(custom_test_frameworks)]` already triggered a deny-by-default future-incompatibility lint since Rust 1.77, but will now become a hard error.
- [Fix borrow checking some always-true patterns.](https://github.com/rust-lang/rust/pull/139042)
  The borrow checker was overly permissive in some cases, allowing programs that shouldn't have compiled.
- [Update the minimum external LLVM to 19.](https://github.com/rust-lang/rust/pull/139275)
- [Make it a hard error to use a vector type with a non-Rust ABI without enabling the required target feature.](https://github.com/rust-lang/rust/pull/139309)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
