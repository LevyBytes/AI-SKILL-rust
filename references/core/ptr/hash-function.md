# `std::ptr::hash` function

```rust
pub fn hash<T: PointeeSized, S: Hasher>(hashee: *const T, into: &mut S)
```

`std::ptr::hash`, also `core::ptr::hash`. Stable since 1.35.0.

Hash a raw pointer.

This can be used to hash a `&T` reference (which coerces to `*const T` implicitly)
by its address rather than the value it points to
(which is what the `Hash for &T` implementation does).

## Examples

```rust
use std::hash::{DefaultHasher, Hash, Hasher};
use std::ptr;

let five = 5;
let five_ref = &five;

let mut hasher = DefaultHasher::new();
ptr::hash(five_ref, &mut hasher);
let actual = hasher.finish();

let mut hasher = DefaultHasher::new();
(five_ref as *const i32).hash(&mut hasher);
let expected = hasher.finish();

assert_eq!(actual, expected);
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L2617).
