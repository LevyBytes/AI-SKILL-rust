# `UniqueRc`: equality with `PartialEq`

```rust
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for UniqueRc<T, A> {
    fn eq(&self, other: &Self) -> bool;
    fn ne(&self, other: &Self) -> bool;
}
```

Nightly-only: `unique_rc_arc`.

## `eq`

Equality for two `UniqueRc`s.

Two `UniqueRc`s are equal if their inner values are equal.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;

let five = UniqueRc::new(5);

assert!(five == UniqueRc::new(5));
```

## `ne`

Inequality for two `UniqueRc`s.

Two `UniqueRc`s are not equal if their inner values are not equal.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;

let five = UniqueRc::new(5);

assert!(five != UniqueRc::new(6));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4136).
