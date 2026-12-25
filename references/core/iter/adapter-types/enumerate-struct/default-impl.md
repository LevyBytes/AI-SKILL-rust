# `Enumerate`: `Default` implementation

```rust
impl<I: Default> Default for Enumerate<I> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an `Enumerate` iterator from the default value of `I`

```rust
# use core::slice;
# use std::iter::Enumerate;
let iter: Enumerate<slice::Iter<'_, u8>> = Default::default();
assert_eq!(iter.len(), 0);
```

Source: [`enumerate.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/enumerate.rs#L306).
