# `std::mem::DropGuard` struct

```rust
pub struct DropGuard<T, F>
where
    F: FnOnce(T),
{ /* private fields */ }
```

`std::mem::DropGuard`, also `core::mem::DropGuard`. Stable since 1.100.0.

Wrap a value and run a closure when dropped.

This is useful for quickly creating destructors inline.

## Examples

```rust
# #![allow(unused)]

use std::mem::DropGuard;

{
    // Create a new guard around a string that will
    // print its value when dropped.
    let s = String::from("Chashu likes tuna");
    let mut s = DropGuard::new(s, |s| println!("{s}"));

    // Modify the string contained in the guard.
    s.push_str("!!!");

    // The guard will be dropped here, printing:
    // "Chashu likes tuna!!!"
}
```

## `new`

```rust
#[must_use]
pub fn new(inner: T, f: F) -> Self
```

`impl<T, F> DropGuard<T, F> where F: FnOnce(T)`. Stable since 1.100.0; const is nightly-only: `const_drop_guard`.

Create a new instance of `DropGuard`.

### Example

```rust
# #![allow(unused)]

use std::mem::DropGuard;

let value = String::from("Chashu likes tuna");
let guard = DropGuard::new(value, |s| println!("{s}"));
```

## `dismiss`

```rust
pub fn dismiss(guard: Self) -> T
```

`impl<T, F> DropGuard<T, F> where F: FnOnce(T)`. Stable since 1.100.0; const is nightly-only: `const_drop_guard`.

Consumes the `DropGuard`, returning the wrapped value.

This will not execute the closure. It is typically preferred to call
this function instead of `mem::forget` because it will return the stored
value and drop variables captured by the closure instead of leaking their
owned resources.

### Example

```rust
# #![allow(unused)]

use std::mem::DropGuard;

let value = String::from("Nori likes chicken");
let guard = DropGuard::new(value, |s| println!("{s}"));
assert_eq!(DropGuard::dismiss(guard), "Nori likes chicken");
```

## Trait implementations

```rust
impl<T, F> Deref for DropGuard<T, F> where F: FnOnce(T)
impl<T, F> DerefMut for DropGuard<T, F> where F: FnOnce(T)
impl<T, F> Drop for DropGuard<T, F> where F: FnOnce(T)
impl<T, F> Debug for DropGuard<T, F> where T: Debug, F: FnOnce(T)
```

Source: [`drop_guard.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/drop_guard.rs#L33).
