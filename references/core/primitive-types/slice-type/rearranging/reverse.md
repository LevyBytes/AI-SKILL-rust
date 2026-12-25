# `slice`: `reverse`

```rust
pub const fn reverse(&mut self)
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.90.0.

Reverses the order of elements in the slice, in place.

## Examples

```rust
let mut v = [1, 2, 3];
v.reverse();
assert!(v == [3, 2, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L979).
