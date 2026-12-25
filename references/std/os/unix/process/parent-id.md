# `std::os::unix::process`: `parent_id`

## `os::unix::process` module

Module `std::os::unix::process`. Stable since 1.0.0.

Unix-specific extensions to primitives in the [`std::process`](../../../process/spawning-a-process.md) module.

## `parent_id`

```rust
#[must_use]
pub fn parent_id() -> u32
```

`std::os::unix::process::parent_id`. Stable since 1.27.0.

Returns the OS-assigned process identifier associated with this process's parent.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs).
