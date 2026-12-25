# `String`: releasing capacity with `shrink_to_fit` and `shrink_to`

## `shrink_to_fit`

```rust
pub fn shrink_to_fit(&mut self)
```

`impl String`. Stable since 1.0.0.

Shrinks the capacity of this `String` to match its length.

### Examples

```rust
let mut s = String::from("foo");

s.reserve(100);
assert!(s.capacity() >= 100);

s.shrink_to_fit();
assert_eq!(3, s.capacity());
```

## `shrink_to`

```rust
pub fn shrink_to(&mut self, min_capacity: usize)
```

`impl String`. Stable since 1.56.0.

Shrinks the capacity of this `String` with a lower bound.

The capacity will remain at least as large as both the length
and the supplied value.

If the current capacity is less than the lower limit, this is a no-op.

### Examples

```rust
let mut s = String::from("foo");

s.reserve(100);
assert!(s.capacity() >= 100);

s.shrink_to(10);
assert!(s.capacity() >= 10);
s.shrink_to(0);
assert!(s.capacity() >= 3);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1404).
