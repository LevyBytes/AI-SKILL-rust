# `OnceLock` implementations of `PartialEq`

```rust
impl<T: PartialEq> PartialEq for OnceLock<T> {
    fn eq(&self, other: &OnceLock<T>) -> bool;
}
```

Stable since 1.70.0.

Equality for two `OnceLock`s.

Two `OnceLock`s are equal if they either both contain values and their
values are equal, or if neither contains a value.

## Examples

```rust
use std::sync::OnceLock;

let five = OnceLock::new();
five.set(5).unwrap();

let also_five = OnceLock::new();
also_five.set(5).unwrap();

assert!(five == also_five);

assert!(OnceLock::<u32>::new() == OnceLock::<u32>::new());
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L728).
