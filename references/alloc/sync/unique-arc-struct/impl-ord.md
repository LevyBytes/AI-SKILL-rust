# `UniqueArc`: total ordering with `Ord`

```rust
impl<T: ?Sized + Ord, A: Allocator> Ord for UniqueArc<T, A> {
    fn cmp(&self, other: &UniqueArc<T, A>) -> Ordering;
}
```

Nightly-only: `unique_rc_arc`.

Comparison for two `UniqueArc`s.

The two are compared by calling `cmp()` on their inner values.

## Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;
use std::cmp::Ordering;

let five = UniqueArc::new(5);

assert_eq!(Ordering::Less, five.cmp(&UniqueArc::new(6)));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4755).
