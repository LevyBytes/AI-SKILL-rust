# `String`: `capacity`

```rust
#[must_use]
pub const fn capacity(&self) -> usize
```

`impl String`. Stable since 1.0.0; const since 1.87.0.

Returns this `String`'s capacity, in bytes.

## Examples

```rust
let s = String::with_capacity(10);

assert!(s.capacity() >= 10);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1211).
