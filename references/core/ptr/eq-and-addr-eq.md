# `std::ptr`: comparing pointers with `eq` and `addr_eq`

## `eq`

```rust
#[must_use = "pointer comparison produces a value"]
pub fn eq<T: PointeeSized>(a: *const T, b: *const T) -> bool
```

`std::ptr::eq`, also `core::ptr::eq`. Stable since 1.17.0.

Compares raw pointers for equality.

This is the same as using the `==` operator, but less generic:
the arguments have to be `*const T` raw pointers,
not anything that implements `PartialEq`.

This can be used to compare `&T` references (which coerce to `*const T` implicitly)
by their address rather than comparing the values they point to
(which is what the `PartialEq for &T` implementation does).

When comparing wide pointers, both the address and the metadata are tested for equality.
However, note that comparing trait object pointers (`*const dyn Trait`) is unreliable: pointers
to values of the same underlying type can compare inequal (because vtables are duplicated in
multiple codegen units), and pointers to values of *different* underlying type can compare equal
(since identical vtables can be deduplicated within a codegen unit).

### Examples

```rust
use std::ptr;

let five = 5;
let other_five = 5;
let five_ref = &five;
let same_five_ref = &five;
let other_five_ref = &other_five;

assert!(five_ref == same_five_ref);
assert!(ptr::eq(five_ref, same_five_ref));

assert!(five_ref == other_five_ref);
assert!(!ptr::eq(five_ref, other_five_ref));
```

Slices are also compared by their length (fat pointers):

```rust
let a = [1, 2, 3];
assert!(std::ptr::eq(&a[..3], &a[..3]));
assert!(!std::ptr::eq(&a[..2], &a[..3]));
assert!(!std::ptr::eq(&a[0..2], &a[1..3]));
```

## `addr_eq`

```rust
#[must_use = "pointer comparison produces a value"]
pub fn addr_eq<T: PointeeSized, U: PointeeSized>(p: *const T, q: *const U) -> bool
```

`std::ptr::addr_eq`, also `core::ptr::addr_eq`. Stable since 1.76.0.

Compares the *addresses* of the two pointers for equality,
ignoring any metadata in fat pointers.

If the arguments are thin pointers of the same type,
then this is the same as [`eq`](#eq).

### Examples

```rust
use std::ptr;

let whole: &[i32; 3] = &[1, 2, 3];
let first: &i32 = &whole[0];

assert!(ptr::addr_eq(whole, first));
assert!(!ptr::eq::<dyn std::fmt::Debug>(whole, first));
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L2510).
