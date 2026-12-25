# `std::os::windows::fs`: `FileTimesExt::set_created` and `OpenOptionsExt2`

## `std::os::windows::fs` module

Module `std::os::windows::fs`. Stable since 1.0.0.

Windows-specific extensions to primitives in the [`std::fs`](../../../fs/fs-module.md) module.

## `FileTimesExt` trait

```rust
pub trait FileTimesExt
```

`std::os::windows::fs::FileTimesExt`. Stable since 1.75.0.

Windows-specific extensions to [`fs::FileTimes`](../../../fs/file-times-struct.md).

### `set_created`

```rust
fn set_created(self, t: SystemTime) -> Self
```

Required. Stable since 1.75.0.

Set the creation time of a file.

## `OpenOptionsExt2` trait

```rust
pub trait OpenOptionsExt2
```

`std::os::windows::fs::OpenOptionsExt2`. Nightly-only: `windows_freeze_file_times`.

### `freeze_last_access_time`

```rust
fn freeze_last_access_time(&mut self, freeze: bool) -> &mut Self
```

Required. Nightly-only: `windows_freeze_file_times`.

If set to `true`, prevent the "last access time" of the file from being changed.

Default to `false`.

### `freeze_last_write_time`

```rust
fn freeze_last_write_time(&mut self, freeze: bool) -> &mut Self
```

Required. Nightly-only: `windows_freeze_file_times`.

If set to `true`, prevent the "last write time" of the file from being changed.

Default to `false`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs).
