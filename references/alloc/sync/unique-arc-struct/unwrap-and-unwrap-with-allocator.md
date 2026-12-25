# `UniqueArc`: taking the value out with `unwrap` and `unwrap_with_allocator`

## `unwrap_with_allocator`

```rust
#[must_use]
pub fn unwrap_with_allocator(this: Self) -> (T, A)
```

`impl<T, A: Allocator> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Consumes the `UniqueArc`, returning its wrapped value and allocator.

## `unwrap`

```rust
#[must_use]
pub fn unwrap(this: Self) -> T
```

`impl<T, A: Allocator> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Consumes the `UniqueArc`, returning its wrapped value.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4856).
