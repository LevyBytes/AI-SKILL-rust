# `UniqueRc`: total ordering with `Ord`

```rust
impl<T: ?Sized + Ord, A: Allocator> Ord for UniqueRc<T, A> {
    fn cmp(&self, other: &UniqueRc<T, A>) -> Ordering;
}
```

Nightly-only: `unique_rc_arc`.

Comparison for two `UniqueRc`s.

The two are compared by calling `cmp()` on their inner values.

## Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;
use std::cmp::Ordering;

let five = UniqueRc::new(5);

assert_eq!(Ordering::Less, five.cmp(&UniqueRc::new(6)));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4276).
