# `std::os::unix::fs::FileTypeExt` trait

`std::os::unix::fs::FileTypeExt`.

```rust
pub trait FileTypeExt
```

Stable since 1.5.0.

Unix-specific extensions for [`fs::FileType`](../../../../fs/file-type-struct/file-type-struct.md).

Adds support for special Unix file types such as block/character devices,
pipes, and sockets.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L921).
