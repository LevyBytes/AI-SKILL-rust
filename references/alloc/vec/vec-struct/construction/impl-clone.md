# `Vec`: copying with `Clone` and `clone_from`

```rust
impl<T: Clone, A: Allocator + Clone> Clone for Vec<T, A> {
    fn clone(&self) -> Self;
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

## `clone`

Creates a new `Vec` by deep-copying the contents of an existing `Vec`.

This method will allocate a new `Vec` and `clone` all of `self`'s contents
into it. The capacity of the duplicate `Vec` is not forced to match the
capacity of the original.

## `clone_from`

Overwrites the contents of `self` with a clone of the contents of `source`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation if possible. Additionally, if the element type
`T` overrides `clone_from()`, this will reuse the resources of `self`'s
elements as well.

### Examples

```rust
let x = vec![5, 6, 7];
let mut y = vec![8, 9, 10];
let yp: *const i32 = y.as_ptr();

y.clone_from(&x);

// The value is the same
assert_eq!(x, y);

// And no reallocation occurred
assert_eq!(yp, y.as_ptr());
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3832).
