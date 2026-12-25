# `std::mem::align_of_val_raw` function

```rust
#[must_use]
pub const unsafe fn align_of_val_raw<T: ?Sized>(val: *const T) -> usize
```

`std::mem::align_of_val_raw`, also `core::mem::align_of_val_raw`. Stable since 1.99.0; const since 1.99.0.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to, in
bytes.

This function is identical to [`align_of_val()`](align-of-and-align-of-val.md#align_of_val), except that it can be used with raw pointers
in situations where it would be unsound or undesirable to convert them to
[`&` references](../primitive-types/reference-type/reference-type.md) and impose the aliasing rules that come with that.

## Safety

This function is safe to call if the pointer is safe to reborrow as `&T`
(in which case you could also call [`align_of_val`](align-of-and-align-of-val.md#align_of_val)).
Otherwise, the following conditions must hold:

- [When the call is safe for a `Sized` type and for each kind of unsized tail](size-of-val-raw-function.md#safety).

[What *unsized tail* means here](size-of-val-raw-function.md#safety).

[The call is allowed wherever `val` may become a shared reference](size-of-val-raw-function.md#safety).

## Examples

```rust
use std::mem;

assert_eq!(4, unsafe { mem::align_of_val_raw(&5i32) });
```

(Caution: [it is not guaranteed](../../language/type-system/type-layout/primitive-data-layout.md) that the alignment of `i32` is `4`;
that is, the above assertion does not pass on all platforms.)

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L640).
