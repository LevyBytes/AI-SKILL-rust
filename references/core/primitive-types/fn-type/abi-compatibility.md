# Primitive type `fn`: ABI compatibility between two signatures

## ABI compatibility

Generally, when a function is declared with one signature and called via a function pointer with
a different signature, the two signatures must be *ABI-compatible* or else calling the function
via that function pointer is Undefined Behavior. ABI compatibility is a lot stricter than merely
having the same memory layout; for example, even if `i32` and `f32` have the same size and
alignment, they might be passed in different registers and hence not be ABI-compatible.

ABI compatibility as a concern only arises in code that alters the type of function pointers,
and code that imports functions via `extern` blocks. Altering the type of function pointers is
wildly unsafe (as in, a lot more unsafe than even [`transmute_copy`](../../mem/transmute-copy-function.md)), and
should only occur in the most exceptional circumstances. Most Rust code just imports functions
via `use`. So, most likely you do not have to worry about ABI compatibility.

But assuming such circumstances, what are the rules? For this section, we are only considering
the ABI of direct Rust-to-Rust calls (with both definition and callsite visible to the
Rust compiler), not linking in general -- once functions are imported via `extern` blocks, there
are more things to consider that we do not go into here. Note that this also applies to
passing/calling functions across language boundaries via function pointers.

**Nothing in this section should be taken as a guarantee for non-Rust-to-Rust calls, even with
types from `core::ffi` or `libc`**.

For two signatures to be considered *ABI-compatible*, they must use a compatible ABI string,
must take the same number of arguments, and the individual argument types and the return types
must be ABI-compatible. The ABI string is declared via `extern "ABI" fn(...) -> ...`; note that
`fn name(...) -> ...` implicitly uses the `"Rust"` ABI string and `extern fn name(...) -> ...`
implicitly uses the `"C"` ABI string.

The ABI strings are guaranteed to be compatible if they are the same, or if the caller ABI
string is `$X-unwind` and the callee ABI string is `$X`, where `$X` is one of the following:
"C", "aapcs", "fastcall", "stdcall", "system", "sysv64", "thiscall", "vectorcall", "win64".

The following types are guaranteed to be ABI-compatible:

- `*const T`, `*mut T`, `&T`, `&mut T`, `Box<T>` (specifically, only `Box<T, Global>`), and
  `NonNull<T>` are all ABI-compatible with each other for all `T`. They are also ABI-compatible
  with each other for _different_ `T` if they have the same metadata type (`<T as Pointee>::Metadata`). However, see the [Control Flow Integrity](../../../unstable-features/compiler-flags/sanitizers-and-hardening/sanitizer-control-flow-integrity.md#controlflowintegrity) docs for caveats.
- `usize` is ABI-compatible with the `uN` integer type of the same size, and likewise `isize` is
  ABI-compatible with the `iN` integer type of the same size.
- `char` is ABI-compatible with `u32`.
- Any two `fn` (function pointer) types are ABI-compatible with each other if they have the same
  ABI string or the ABI string only differs in a trailing `-unwind`, independent of the rest of
  their signature. (This means you can pass `fn()` to a function expecting `fn(i32)`, and the
  call will be valid ABI-wise. The callee receives the result of transmuting the function pointer
  from `fn()` to `fn(i32)`; that transmutation is itself a well-defined operation, it's just
  almost certainly UB to later call that function pointer.)
- Any two types with size 0 and alignment 1 are ABI-compatible.
- A `repr(transparent)` type `T` is ABI-compatible with its unique non-trivial field, i.e., the
  unique field that doesn't have size 0 and alignment 1 (if there is such a field).
- `i32` is ABI-compatible with `NonZero<i32>`, and similar for all other integer types.
- If `T` is guaranteed to be subject to the [null pointer
  optimization](../../option/representation.md#representation), and `E` is an enum satisfying the following
  requirements, then `T` and `E` are ABI-compatible. Such an enum `E` is called "option-like".
  - The enum `E` uses the [`Rust` representation](../../../language/type-system/type-layout/the-rust-representation.md#the-rust-representation), and is not modified by the `align` or
    `packed` representation modifiers.
  - The enum `E` has exactly two variants.
  - One variant has exactly one field, of type `T`.
  - All fields of the other variant are zero-sized with 1-byte alignment.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
