# `std::fs::DirEntry` struct

`std::fs::DirEntry`.

```rust
pub struct DirEntry(/* private fields */);
```

Stable since 1.0.0.

Entries returned by the [`ReadDir`](../read-dir-struct.md) iterator.

An instance of `DirEntry` represents an entry inside of a directory on the
filesystem. Each entry can be inspected via methods to learn about the full
path or possibly other metadata through per-platform extension traits.

## Platform-specific behavior

On Unix, the `DirEntry` struct contains an internal reference to the open
directory. Holding `DirEntry` objects will consume a file handle even
after the `ReadDir` iterator is dropped.

Note that this [may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## Trait implementations

```rust
impl Debug for DirEntry
impl DirEntryExt for DirEntry
impl DirEntryExt2 for DirEntry
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L239).
