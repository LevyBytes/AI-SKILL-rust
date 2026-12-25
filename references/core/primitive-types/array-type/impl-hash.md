# `array`: `Hash` agrees with the slice

```rust
impl<T: Hash, const N: usize> Hash for [T; N]
```

Stable since 1.0.0.

The hash of an array is the same as that of the corresponding slice,
as required by the `Borrow` implementation.

```rust
use std::hash::BuildHasher;

let b = std::hash::RandomState::new();
let a: [u8; 3] = [0xa8, 0x3c, 0x09];
let s: &[u8] = &[0xa8, 0x3c, 0x09];
assert_eq!(b.hash_one(a), b.hash_one(s));
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L347).
