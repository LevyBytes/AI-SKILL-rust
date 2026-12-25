# `std::collections::TryReserveErrorKind` enum

```rust
pub enum TryReserveErrorKind {
    CapacityOverflow,
    AllocError {
        layout: Layout,
        /* private fields */
    },
}
```

`std::collections::TryReserveErrorKind`, also `alloc::collections::TryReserveErrorKind`. Nightly-only: `try_reserve_kind`.

Details of the allocation that caused a `TryReserveError`

## Variants

**`CapacityOverflow`**: Error due to the computed capacity exceeding the collection's maximum
(usually `isize::MAX` bytes).

**`AllocError`**: The memory allocator returned an error

Field **`layout: Layout`**: The layout of allocation request that failed

## `From<LayoutError>` for `TryReserveErrorKind`

```rust
impl From<LayoutError> for TryReserveErrorKind {
    fn from(_: LayoutError) -> Self;
}
```

Nightly-only: `try_reserve_kind`; const is nightly-only: `const_convert`.

Always evaluates to `TryReserveErrorKind::CapacityOverflow`.

## Trait implementations

```rust
impl StructuralPartialEq for TryReserveErrorKind
impl PartialEq for TryReserveErrorKind
impl Eq for TryReserveErrorKind
impl Debug for TryReserveErrorKind
impl Clone for TryReserveErrorKind
impl From<TryReserveErrorKind> for TryReserveError
impl From<LayoutError> for TryReserveErrorKind
```

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/mod.rs#L102).
