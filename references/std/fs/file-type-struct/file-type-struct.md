# `std::fs::FileType` struct

`std::fs::FileType`.

```rust
pub struct FileType(/* private fields */);
```

Stable since 1.1.0.

A structure representing a type of file with accessors for each file type.
It is returned by [`Metadata::file_type`](../metadata-struct/file-type.md) method.

## Trait implementations

```rust
impl Copy for FileType
impl Clone for FileType
impl StructuralPartialEq for FileType
impl PartialEq for FileType
impl Eq for FileType
impl Hash for FileType
impl Debug for FileType
impl FileTypeExt for FileType
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L305).
