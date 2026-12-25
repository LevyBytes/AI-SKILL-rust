# `std::io::SeekFrom` enum

```rust
pub enum SeekFrom {
    Start(u64),
    End(i64),
    Current(i64),
}
```

`std::io::SeekFrom`, also `core::io::SeekFrom`. Stable since 1.0.0.

Enumeration of possible methods to seek within an I/O object.

It is used by the [`Seek`](seek-trait/seek-trait.md) trait.

## Variants

**`Start`**: Sets the offset to the provided number of bytes.

**`End`**: Sets the offset to the size of this object plus the specified number of
bytes.

It is possible to seek beyond the end of an object, but it's an error to
seek before byte 0.

**`Current`**: Sets the offset to the current position plus the specified number of
bytes.

It is possible to seek beyond the end of an object, but it's an error to
seek before byte 0.

## Trait implementations

```rust
impl Copy for SeekFrom
impl StructuralPartialEq for SeekFrom
impl PartialEq for SeekFrom
impl Eq for SeekFrom
impl Clone for SeekFrom
impl Debug for SeekFrom
```

Source: [`seek.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/seek.rs#L202).
