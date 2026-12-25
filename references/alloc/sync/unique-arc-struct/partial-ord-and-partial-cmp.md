# `UniqueArc`: `PartialOrd` and `partial_cmp`

## `UniqueArc` implements `PartialOrd`

```rust
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for UniqueArc<T, A> {
    fn partial_cmp(&self, other: &UniqueArc<T, A>) -> Option<Ordering>;
    fn lt(&self, other: &UniqueArc<T, A>) -> bool;
    fn le(&self, other: &UniqueArc<T, A>) -> bool;
    fn gt(&self, other: &UniqueArc<T, A>) -> bool;
    fn ge(&self, other: &UniqueArc<T, A>) -> bool;
}
```

Nightly-only: `unique_rc_arc`.

## `partial_cmp`

Partial comparison for two `UniqueArc`s.

The two are compared by calling `partial_cmp()` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;
use std::cmp::Ordering;

let five = UniqueArc::new(5);

assert_eq!(Some(Ordering::Less), five.partial_cmp(&UniqueArc::new(6)));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4656).
