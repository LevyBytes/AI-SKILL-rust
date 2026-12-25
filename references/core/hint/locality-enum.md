# `std::hint::Locality` enum

```rust
#[non_exhaustive]
pub enum Locality {
    L3,
    L2,
    L1,
}
```

`std::hint::Locality`, also `core::hint::Locality`. Nightly-only: `hint_prefetch`.

The expected temporal locality of a memory prefetch operation.

Locality expresses how likely the prefetched data is to be reused soon,
and therefore which level of cache it should be brought into.

The locality is just a hint, and may be ignored on some targets or by the hardware.

Used with functions like [`prefetch_read`](prefetch-read-and-non-temporal.md#prefetch_read) and [`prefetch_write`](prefetch-write-and-non-temporal.md#prefetch_write).

## Variants

**`L3`**: Data is expected to be reused eventually.

Typically prefetches into L3 cache (if the CPU supports it).

**`L2`**: Data is expected to be reused in the near future.

Typically prefetches into L2 cache.

**`L1`**: Data is expected to be reused very soon.

Typically prefetches into L1 cache.

## Trait implementations

```rust
impl Debug for Locality
impl Clone for Locality
impl Copy for Locality
impl StructuralPartialEq for Locality
impl PartialEq for Locality
impl Eq for Locality
impl Hash for Locality
```

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L897).
