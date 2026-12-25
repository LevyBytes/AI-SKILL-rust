# `std::os::darwin::fs::FileTimesExt`: setting a creation time with `set_created`

## `os::darwin::fs` module

Module `std::os::darwin::fs`. Stable since 1.1.0.

Darwin-specific extension traits to [`fs`](../../fs/fs-module.md).

## `FileTimesExt` trait

```rust
pub trait FileTimesExt
```

`std::os::darwin::fs::FileTimesExt`. Stable since 1.75.0.

OS-specific extensions to [`fs::FileTimes`](../../fs/file-times-struct.md).

### `set_created`

```rust
fn set_created(self, t: SystemTime) -> Self
```

Required. Stable since 1.75.0.

Set the creation time of a file.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/darwin/fs.rs).
