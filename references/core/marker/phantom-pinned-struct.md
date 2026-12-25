# `std::marker::PhantomPinned` struct

```rust
pub struct PhantomPinned;
```

`std::marker::PhantomPinned`, also `core::marker::PhantomPinned`. Stable since 1.33.0.

A marker type which does not implement `Unpin`.

If a type contains a `PhantomPinned`, it will not implement `Unpin` by default.

## Trait implementations

```rust
impl Debug for PhantomPinned
impl Default for PhantomPinned
impl Copy for PhantomPinned
impl Clone for PhantomPinned
impl Eq for PhantomPinned
impl StructuralPartialEq for PhantomPinned
impl PartialEq for PhantomPinned
impl Ord for PhantomPinned
impl PartialOrd for PhantomPinned
impl Hash for PhantomPinned
impl !Unpin for PhantomPinned
impl !UnsafeUnpin for PhantomPinned
```

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1027).
