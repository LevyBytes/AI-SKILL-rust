# `String`: `reserve_exact`

```rust
pub fn reserve_exact(&mut self, additional: usize)
```

`impl String`. Stable since 1.0.0.

Reserves the minimum capacity for at least `additional` bytes more than
the current length. Unlike [`reserve`](reserve.md), this will not
deliberately over-allocate to speculatively avoid frequent allocations.
After calling `reserve_exact`, capacity will be greater than or equal to
`self.len() + additional`. Does nothing if the capacity is already
sufficient.

## Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

## Examples

Basic usage:

```rust
let mut s = String::new();

s.reserve_exact(10);

assert!(s.capacity() >= 10);
```

This might not actually increase the capacity:

```rust
let mut s = String::with_capacity(10);
s.push('a');
s.push('b');

// s now has a length of 2 and a capacity of at least 10
let capacity = s.capacity();
assert_eq!(2, s.len());
assert!(capacity >= 10);

// Since we already have at least an extra 8 capacity, calling this...
s.reserve_exact(8);

// ... doesn't actually increase.
assert_eq!(capacity, s.capacity());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1308).
