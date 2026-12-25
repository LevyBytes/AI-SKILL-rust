# `std::mem::size_of_val` function

```rust
#[must_use]
pub const fn size_of_val<T: ?Sized>(val: &T) -> usize
```

`std::mem::size_of_val`, also `core::mem::size_of_val`. Stable since 1.0.0; const since 1.85.0.

Returns the size of the pointed-to value in bytes.

This is usually the same as [`size_of::<T>()`](size-of-function.md). However, when `T` *has* no
statically-known size, e.g., a slice [`[T]`](../primitive-types/slice-type/slice-type.md) or a [trait object](../../book/object-oriented-programming-features/using-trait-objects-to-abstract-over-shared.md),
then `size_of_val` can be used to get the dynamically-known size.

## Examples

```rust
assert_eq!(4, size_of_val(&5i32));

let x: [u8; 13] = [0; 13];
let y: &[u8] = &x;
assert_eq!(13, size_of_val(y));
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L410).
