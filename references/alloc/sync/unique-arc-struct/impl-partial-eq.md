# `UniqueArc`: equality with `PartialEq`

```rust
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for UniqueArc<T, A> {
    fn eq(&self, other: &Self) -> bool;
}
```

Nightly-only: `unique_rc_arc`.

Equality for two `UniqueArc`s.

Two `UniqueArc`s are equal if their inner values are equal.

## Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;

let five = UniqueArc::new(5);

assert!(five == UniqueArc::new(5));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4634).
