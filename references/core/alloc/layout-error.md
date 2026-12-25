# `LayoutError` and its deprecated alias `LayoutErr`

## `LayoutErr` type alias

```rust
pub type LayoutErr = LayoutError;
```

`std::alloc::LayoutErr`, also `core::alloc::LayoutErr`. Stable since 1.28.0. Deprecated since 1.52.0: Name does not follow std convention, use LayoutError.

## `LayoutError` struct

```rust
#[non_exhaustive]
pub struct LayoutError;
```

`std::alloc::LayoutError`, also `core::alloc::LayoutError`. Stable since 1.50.0.

The `LayoutError` is returned when the parameters given
to `Layout::from_size_align`
or some other `Layout` constructor
do not satisfy its documented constraints.

### Trait implementations

```rust
impl Clone for LayoutError
impl StructuralPartialEq for LayoutError
impl PartialEq for LayoutError
impl Eq for LayoutError
impl Debug for LayoutError
impl Error for LayoutError
impl Display for LayoutError
```

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L603).
