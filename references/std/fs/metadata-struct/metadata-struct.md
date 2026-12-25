# `std::fs::Metadata` struct

`std::fs::Metadata`.

```rust
pub struct Metadata(/* private fields */);
```

Stable since 1.0.0.

Metadata information about a file.

This structure is returned from the [`metadata`](../metadata-and-symlink-metadata.md#metadata) or
[`symlink_metadata`](../metadata-and-symlink-metadata.md#symlink_metadata) function or method and represents known
metadata about a file such as its permissions, size, modification
times, etc.

## Trait implementations

```rust
impl Clone for Metadata
impl Debug for Metadata
impl MetadataExt for Metadata
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L202).
