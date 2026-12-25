# `Vec`: `clear`

```rust
pub fn clear(&mut self)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Clears the vector, removing all values.

Note that this method has no effect on the allocated capacity
of the vector.

## Examples

```rust
let mut v = vec![1, 2, 3];

v.clear();

assert!(v.is_empty());
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3022).
