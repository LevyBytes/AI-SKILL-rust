# `std::sync::Weak`: counting pointers with `strong_count` and `weak_count`

## `strong_count`

```rust
#[must_use]
pub fn strong_count(&self) -> usize
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.41.0.

Gets the number of strong (`Arc`) pointers pointing to this allocation.

If `self` was created using [`Weak::new`](new-new-in-and-allocator.md#new), this will return 0.

## `weak_count`

```rust
#[must_use]
pub fn weak_count(&self) -> usize
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.41.0.

Gets an approximation of the number of `Weak` pointers pointing to this
allocation.

If `self` was created using [`Weak::new`](new-new-in-and-allocator.md#new), or if there are no remaining
strong pointers, this will return 0.

### Accuracy

Due to implementation details, the returned value can be off by 1 in
either direction when other threads are manipulating any `Arc`s or
`Weak`s pointing to the same allocation.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3473).
