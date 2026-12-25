# `std::slice::Join` trait

```rust
pub trait Join<Separator>
```

`std::slice::Join`, also `alloc::slice::Join`. Nightly-only: `slice_concat_trait`.

Helper trait for [`[T]::join`](concat-join-and-connect.md)

## `Output`

```rust
type Output
```

Required. Nightly-only: `slice_concat_trait`.

The resulting type after concatenation

## `join`

```rust
fn join(slice: &Self, sep: Separator) -> Self::Output
```

Required. Nightly-only: `slice_concat_trait`.

Implementation of `[T]::join`

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L729).
