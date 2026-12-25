# `std::fs::ReadDir` struct

```rust
pub struct ReadDir(/* private fields */);
```

`std::fs::ReadDir`. Stable since 1.0.0.

Iterator over the entries in a directory.

This iterator is returned from the [`read_dir`](read-dir-function.md) function of this module and
will yield instances of [`io::Result<DirEntry>`](../../core/io/result-alias.md). Through a [`DirEntry`](dir-entry-struct/dir-entry-struct.md)
information like the entry's path and possibly other metadata can be
learned.

The order in which this iterator returns entries is platform and filesystem
dependent.

## Errors

This [`io::Result`](../../core/io/result-alias.md) will be an [`Err`](../../core/result/result-enum/result-enum.md) if an error occurred while fetching
the next entry from the OS.

## Trait implementations

```rust
impl Debug for ReadDir
impl Iterator for ReadDir
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L220).
