# `Arc`: pinned pointers with `pin`, `try_pin`, `pin_in` and `try_pin_in`

## `pin`

```rust
#[must_use]
pub fn pin(data: T) -> Pin<Arc<T>>
```

`impl<T> Arc<T>`. Stable since 1.33.0.

Constructs a new `Pin<Arc<T>>`. If `T` does not implement `Unpin`, then
`data` will be pinned in memory and unable to be moved.

## `try_pin`

```rust
pub fn try_pin(data: T) -> Result<Pin<Arc<T>>, AllocError>
```

`impl<T> Arc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Pin<Arc<T>>`, return an error if allocation fails.

## `pin_in`

```rust
pub fn pin_in(data: T, alloc: A) -> Pin<Arc<T, A>>
where
    A: 'static,
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Pin<Arc<T, A>>` in the provided allocator. If `T` does not implement `Unpin`,
then `data` will be pinned in memory and unable to be moved.

## `try_pin_in`

```rust
pub fn try_pin_in(data: T, alloc: A) -> Result<Pin<Arc<T, A>>, AllocError>
where
    A: 'static,
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Pin<Arc<T, A>>` in the provided allocator, return an error if allocation
fails.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L586).
