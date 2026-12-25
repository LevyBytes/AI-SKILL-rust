# `std::os::windows::process`: `ExitStatusExt::from_raw`, `ExitCodeExt::from_raw` and `ChildExt::main_thread_handle`

## `std::os::windows::process` module

Module `std::os::windows::process`. Stable since 1.2.0.

Windows-specific extensions to primitives in the [`std::process`](../../../process/spawning-a-process.md) module.

## `ExitStatusExt` trait

```rust
pub trait ExitStatusExt
```

`std::os::windows::process::ExitStatusExt`. Stable since 1.12.0.

Windows-specific extensions to [`process::ExitStatus`](../../../process/exit-status-struct/exit-status-struct.md).

### `from_raw`

```rust
fn from_raw(raw: u32) -> Self
```

Required. Stable since 1.12.0.

Creates a new `ExitStatus` from the raw underlying `u32` return value of
a process.

## `ExitCodeExt` trait

```rust
pub trait ExitCodeExt
```

`std::os::windows::process::ExitCodeExt`. Nightly-only: `windows_process_exit_code_from`.

Windows-specific extensions to [`process::ExitCode`](../../../process/exit-code-struct/exit-code-struct.md).

### `from_raw`

```rust
fn from_raw(raw: u32) -> Self
```

Required. Nightly-only: `windows_process_exit_code_from`.

Creates a new `ExitCode` from the raw underlying `u32` return value of
a process.

The exit code should not be 259, as this conflicts with the `STILL_ACTIVE`
macro returned from the `GetExitCodeProcess` function to signal that the
process has yet to run to completion.

## `ChildExt` trait

```rust
pub trait ChildExt
```

`std::os::windows::process::ChildExt`. Stable since 1.100.0.

### `main_thread_handle`

```rust
fn main_thread_handle(&self) -> BorrowedHandle<'_>
```

Required. Stable since 1.100.0.

Extracts the main thread raw handle, without taking ownership

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs).
