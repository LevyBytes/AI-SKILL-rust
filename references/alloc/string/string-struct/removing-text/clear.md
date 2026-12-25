# `String`: `clear`

```rust
pub fn clear(&mut self)
```

`impl String`. Stable since 1.0.0.

Truncates this `String`, removing all contents.

While this means the `String` will have a length of zero, it does not
touch its capacity.

## Examples

```rust
let mut s = String::from("foo");

s.clear();

assert!(s.is_empty());
assert_eq!(0, s.len());
assert_eq!(3, s.capacity());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1983).
