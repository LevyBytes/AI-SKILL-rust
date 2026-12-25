# `Alignment`: `of_val_raw`

```rust
#[must_use]
pub const unsafe fn of_val_raw<T: MetaSized>(val: *const T) -> Self
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to.

This function is identical to [`Alignment::of_val()`](of-and-of-val.md#of_val), except that it can be used with raw
pointers in situations where it would be unsound or undesirable to convert them to
[`&` references](../../primitive-types/reference-type/reference-type.md) and impose the aliasing rules that come with that.

## Safety

This function is safe to call if the pointer is safe to reborrow as `&T`
(in which case you could also call [`of_val`](of-and-of-val.md#of_val)).
Otherwise, the following conditions must hold:

- If `T` is `Sized`, this function is always safe to call.
- If the unsized tail of `T` is:
    - a [slice](../../primitive-types/slice-type/slice-type.md), then the length of the slice tail must be an initialized
      integer, and the size of the *entire value*
      (dynamic tail length + statically sized prefix) must fit in `isize`.
      For the special case where the dynamic tail length is 0, this function
      is safe to call.
    - a [trait object](../../../book/object-oriented-programming-features/using-trait-objects-to-abstract-over-shared.md), then the vtable part of the pointer must point
      to a valid vtable acquired by an unsizing coercion, and the size
      of the *entire value* (dynamic tail length + statically sized prefix)
      must fit in `isize`.
    - an (unstable) [extern type](../../../unstable-features/language-features/types-and-traits/types-and-traits-features.md), then this function is always safe to
      call, but may panic or otherwise return the wrong value, as the
      extern type's layout is not known. This is the same behavior as
      [`Alignment::of_val`](of-and-of-val.md#of_val) on a reference to a type with an extern type tail.
    - otherwise, it is conservatively not allowed to call this function.

## Examples

```rust
#![feature(ptr_alignment_type)]
use std::mem::Alignment;

assert_eq!(unsafe { Alignment::of_val_raw(&5i32) }.as_usize(), 4);
```

(Caution: [it is not guaranteed](../../../language/type-system/type-layout/primitive-data-layout.md) that the alignment of `i32` is `4`;
that is, the above assertion does not pass on all platforms.)

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L157).
