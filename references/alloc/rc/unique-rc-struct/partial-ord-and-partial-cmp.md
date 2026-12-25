# `UniqueRc`: `PartialOrd` and `partial_cmp`

## `UniqueRc` implements `PartialOrd`

```rust
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for UniqueRc<T, A> {
    fn partial_cmp(&self, other: &UniqueRc<T, A>) -> Option<Ordering>;
    fn lt(&self, other: &UniqueRc<T, A>) -> bool;
    fn le(&self, other: &UniqueRc<T, A>) -> bool;
    fn gt(&self, other: &UniqueRc<T, A>) -> bool;
    fn ge(&self, other: &UniqueRc<T, A>) -> bool;
}
```

Nightly-only: `unique_rc_arc`.

## `partial_cmp`

Partial comparison for two `UniqueRc`s.

The two are compared by calling `partial_cmp()` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;
use std::cmp::Ordering;

let five = UniqueRc::new(5);

assert_eq!(Some(Ordering::Less), five.partial_cmp(&UniqueRc::new(6)));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4177).
