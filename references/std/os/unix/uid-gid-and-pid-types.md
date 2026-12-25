# `std::os::unix::raw`: `uid_t`, `gid_t` and `pid_t`

## `os::unix::raw` module

Module `std::os::unix::raw`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

Unix-specific primitives available on all unix platforms.

## `uid_t` type alias

```rust
pub type uid_t = u32;
```

`std::os::unix::raw::uid_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `gid_t` type alias

```rust
pub type gid_t = u32;
```

`std::os::unix::raw::gid_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `pid_t` type alias

```rust
pub type pid_t = i32;
```

`std::os::unix::raw::pid_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/raw.rs).
