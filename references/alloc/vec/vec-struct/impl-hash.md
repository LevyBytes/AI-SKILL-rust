# `Vec`: hashing with `Hash`

```rust
impl<T: Hash, A: Allocator> Hash for Vec<T, A>
```

Stable since 1.0.0.

The hash of a vector is the same as that of the corresponding slice,
as required by the `core::borrow::Borrow` implementation.

```rust
use std::hash::BuildHasher;

let b = std::hash::RandomState::new();
let v: Vec<u8> = vec![0xa8, 0x3c, 0x09];
let s: &[u8] = &[0xa8, 0x3c, 0x09];
assert_eq!(b.hash_one(v), b.hash_one(s));
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3882).
