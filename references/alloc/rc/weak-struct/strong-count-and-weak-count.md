# `std::rc::Weak`: counting pointers with `strong_count` and `weak_count`

## `strong_count`

```rust
#[must_use]
pub fn strong_count(&self) -> usize
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.41.0.

Gets the number of strong (`Rc`) pointers pointing to this allocation.

If `self` was created using [`Weak::new`](new-new-in-and-allocator.md#new), this will return 0.

## `weak_count`

```rust
#[must_use]
pub fn weak_count(&self) -> usize
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.41.0.

Gets the number of `Weak` pointers pointing to this allocation.

If no strong pointers remain, this will return zero.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3679).
