# `std::os::windows::raw`: `HANDLE` and `SOCKET`

## `os::windows::raw` module

Module `std::os::windows::raw`. Stable since 1.1.0.

Windows-specific primitives.

## `HANDLE` type alias

```rust
pub type HANDLE = *mut c_void;
```

`std::os::windows::raw::HANDLE`. Stable since 1.1.0.

## `SOCKET` type alias

```rust
pub type SOCKET = u64;
```

`std::os::windows::raw::SOCKET`. Stable since 1.1.0. Available with `cfg(true)`.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/raw.rs).
