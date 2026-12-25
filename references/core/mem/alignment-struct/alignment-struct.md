# `std::mem::Alignment` struct and its deprecated alias `std::ptr::Alignment`

## `std::mem::Alignment` struct

```rust
#[repr(transparent)]
pub struct Alignment { /* private fields */ }
```

`std::mem::Alignment`, also `core::mem::Alignment`.

Nightly-only: `ptr_alignment_type`.

A type storing a `usize` which is a power of two, and thus
represents a possible alignment in the Rust abstract machine.

Note that particularly large alignments, while representable in this type,
are likely not to be supported by actual allocators and linkers.

### Trait implementations

```rust
impl Clone for Alignment
impl StructuralPartialEq for Alignment
impl PartialEq for Alignment
impl Eq for Alignment
impl Copy for Alignment
impl Debug for Alignment
impl TryFrom<NonZero<usize>> for Alignment
impl TryFrom<usize> for Alignment
impl From<Alignment> for NonZero<usize>
impl From<Alignment> for usize
impl Ord for Alignment
impl PartialOrd for Alignment
impl Hash for Alignment
impl Default for Alignment
```

## `Alignment` type alias

```rust
pub type Alignment = Alignment;
```

`std::ptr::Alignment`, also `core::ptr::Alignment`. Nightly-only: `ptr_alignment_type`. Deprecated since 1.96.0: moved from `ptr` to `mem`.

Deprecated re-export of mem::Alignment.

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L17), [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
