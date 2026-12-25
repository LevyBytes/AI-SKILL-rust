# `std::alloc::Layout` struct

`std::alloc::Layout`, also `core::alloc::Layout`.

```rust
pub struct Layout { /* private fields */ }
```

Stable since 1.28.0.

Layout of a block of memory.

An instance of `Layout` describes a particular layout of memory.
You build a `Layout` up as an input to give to an allocator.

All layouts have an associated size and a power-of-two alignment. The size, when rounded up to
the nearest multiple of `align`, does not overflow `isize` (i.e., the rounded value will always be
less than or equal to `isize::MAX`).

(Note that layouts are *not* required to have non-zero size,
even though `GlobalAlloc` requires that all memory requests
be non-zero in size. A caller must either ensure that conditions
like this are met, use specific allocators with looser
requirements, or use the more lenient `Allocator` interface.)

## Trait implementations

```rust
impl Copy for Layout
impl Clone for Layout
impl Debug for Layout
impl StructuralPartialEq for Layout
impl PartialEq for Layout
impl Eq for Layout
impl Hash for Layout
```

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L30).
