# `Vec`: `swap_remove`

```rust
pub fn swap_remove(&mut self, index: usize) -> T
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Removes an element from the vector and returns it.

The removed element is replaced by the last element of the vector.

This does not preserve ordering of the remaining elements, but is *O*(1).
If you need to preserve the element order, use [`remove`](remove-and-try-remove.md#remove) instead.

## Panics

Panics if `index` is out of bounds.

## Examples

```rust
let mut v = vec!["foo", "bar", "baz", "qux"];

assert_eq!(v.swap_remove(1), "bar");
assert_eq!(v, ["foo", "qux", "baz"]);

assert_eq!(v.swap_remove(0), "foo");
assert_eq!(v, ["baz", "qux"]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2176).
