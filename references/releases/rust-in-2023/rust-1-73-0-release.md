# Rust 1.73.0 (2023-10-05)

## Language

- [Uplift `clippy::fn_null_check` lint as `useless_ptr_null_checks`.](https://github.com/rust-lang/rust/pull/111717/)
- [Make `noop_method_call` warn by default.](https://github.com/rust-lang/rust/pull/111916/)
- [Support interpolated block for `try` and `async` in macros.](https://github.com/rust-lang/rust/pull/112953/)
- [Make `unconditional_recursion` lint detect recursive drops.](https://github.com/rust-lang/rust/pull/113902/)
- [Future compatibility warning for some impls being incorrectly considered not overlapping.](https://github.com/rust-lang/rust/pull/114023/)
- [The `invalid_reference_casting` lint is now **deny-by-default** (instead of allow-by-default)](https://github.com/rust-lang/rust/pull/112431)

## Compiler

- [Write version information in a `.comment` section like GCC/Clang.](https://github.com/rust-lang/rust/pull/97550/)
- [Add documentation on v0 symbol mangling.](https://github.com/rust-lang/rust/pull/97571/)
- [Stabilize `extern "thiscall"` and `"thiscall-unwind"` ABIs.](https://github.com/rust-lang/rust/pull/114562/)
- [Only check outlives goals on impl compared to trait.](https://github.com/rust-lang/rust/pull/109356/)
- [Infer type in irrefutable slice patterns with fixed length as array.](https://github.com/rust-lang/rust/pull/113199/)
- [Discard default auto trait impls if explicit ones exist.](https://github.com/rust-lang/rust/pull/113312/)
- Add several new tier 3 targets:
    - [`aarch64-unknown-teeos`](https://github.com/rust-lang/rust/pull/113480/)
    - [`csky-unknown-linux-gnuabiv2`](https://github.com/rust-lang/rust/pull/113658/)
    - [`riscv64-linux-android`](https://github.com/rust-lang/rust/pull/112858/)
    - [`riscv64gc-unknown-hermit`](https://github.com/rust-lang/rust/pull/114004/)
    - [`x86_64-unikraft-linux-musl`](https://github.com/rust-lang/rust/pull/113411/)
    - [`x86_64-unknown-linux-ohos`](https://github.com/rust-lang/rust/pull/113061/)
- [Add `wasm32-wasi-preview1-threads` as a tier 2 target.](https://github.com/rust-lang/rust/pull/112922/)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Add `Read`, `Write` and `Seek` impls for `Arc<File>`.](https://github.com/rust-lang/rust/pull/94748/)
- [Merge functionality of `io::Sink` into `io::Empty`.](https://github.com/rust-lang/rust/pull/98154/)
- [Implement `RefUnwindSafe` for `Backtrace`](https://github.com/rust-lang/rust/pull/100455/)
- [Make `ExitStatus` implement `Default`](https://github.com/rust-lang/rust/pull/106425/)
- [`impl SliceIndex<str> for (Bound<usize>, Bound<usize>)`](https://github.com/rust-lang/rust/pull/111081/)
- [Change default panic handler message format.](https://github.com/rust-lang/rust/pull/112849/)
- [Cleaner `assert_eq!` & `assert_ne!` panic messages.](https://github.com/rust-lang/rust/pull/111071/)
- [Correct the (deprecated) Android `stat` struct definitions.](https://github.com/rust-lang/rust/pull/113130/)

## Stabilized APIs

- [Unsigned `{integer}::div_ceil`](../../core/primitive-types/integer-types/division/div-ceil.md#div_ceil)
- [Unsigned `{integer}::next_multiple_of`](../../core/primitive-types/integer-types/division/next-multiple-of.md#next_multiple_of)
- [Unsigned `{integer}::checked_next_multiple_of`](../../core/primitive-types/integer-types/division/checked-next-multiple-of.md#checked_next_multiple_of)
- [`std::ffi::FromBytesUntilNulError`](../../core/ffi/cstr-struct/from-bytes-until-nul.md)
- [`std::os::unix::fs::chown`](../../std/os/unix/fs/chown-fchown-and-lchown.md)
- [`std::os::unix::fs::fchown`](../../std/os/unix/fs/chown-fchown-and-lchown.md)
- [`std::os::unix::fs::lchown`](../../std/os/unix/fs/chown-fchown-and-lchown.md)
- [`LocalKey::<Cell<T>>::get`](../../std/thread/local-key-struct/cell-get-and-set.md#get)
- [`LocalKey::<Cell<T>>::set`](../../std/thread/local-key-struct/cell-get-and-set.md#set)
- [`LocalKey::<Cell<T>>::take`](../../std/thread/local-key-struct/cell-take-and-replace.md#take)
- [`LocalKey::<Cell<T>>::replace`](../../std/thread/local-key-struct/cell-take-and-replace.md#replace)
- [`LocalKey::<RefCell<T>>::with_borrow`](../../std/thread/local-key-struct/ref-cell-with-borrow-and-with-borrow-mut.md#with_borrow)
- [`LocalKey::<RefCell<T>>::with_borrow_mut`](../../std/thread/local-key-struct/ref-cell-with-borrow-and-with-borrow-mut.md#with_borrow_mut)
- [`LocalKey::<RefCell<T>>::set`](../../std/thread/local-key-struct/ref-cell-set.md)
- [`LocalKey::<RefCell<T>>::take`](../../std/thread/local-key-struct/ref-cell-take-and-replace.md)
- [`LocalKey::<RefCell<T>>::replace`](../../std/thread/local-key-struct/ref-cell-take-and-replace.md)

These APIs are now stable in const contexts:

- [`rc::Weak::new`](../../alloc/rc/weak-struct/new-new-in-and-allocator.md#new)
- [`sync::Weak::new`](../../alloc/sync/weak-struct/new-new-in-and-allocator.md#new)
- [`NonNull::as_ref`](../../core/ptr/non-null-struct/as-ref-and-as-mut.md#as_ref)

## Cargo

- [Bail out an error when using `cargo::` in custom build script.](https://github.com/rust-lang/cargo/pull/12332/)

## Compatibility Notes

- [Update the minimum external LLVM to 15.](https://github.com/rust-lang/rust/pull/114148/)
- [Check for non-defining uses of return position `impl Trait`.](https://github.com/rust-lang/rust/pull/112842/)

## Internal Changes

[Internal changes improve performance, not public interfaces](../rust-in-2022/rust-1-65-0-release.md#internal-changes).

- [Remove LLVM pointee types, supporting only opaque pointers.](https://github.com/rust-lang/rust/pull/105545/)
- [Port PGO/LTO/BOLT optimized build pipeline to Rust.](https://github.com/rust-lang/rust/pull/112235/)
- [Replace in-tree `rustc_apfloat` with the new version of the crate.](https://github.com/rust-lang/rust/pull/113843/)
- [Update to LLVM 17.](https://github.com/rust-lang/rust/pull/114048/)
- [Add `internal_features` lint for internal unstable features.](https://github.com/rust-lang/rust/pull/108955/)
- [Mention style for new syntax in tracking issue template.](https://github.com/rust-lang/rust/pull/113586/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
