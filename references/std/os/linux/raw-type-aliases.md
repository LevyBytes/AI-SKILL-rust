# `std::os::linux::raw`: the type aliases from `dev_t` to `time_t`

## `std::os::linux::raw` module

Module `std::os::linux::raw`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

Linux-specific raw type definitions.

## `dev_t` type alias

```rust
pub type dev_t = u64;
```

`std::os::linux::raw::dev_t`, also `std::os::unix::raw::dev_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `mode_t` type alias

```rust
pub type mode_t = u32;
```

`std::os::linux::raw::mode_t`, also `std::os::unix::raw::mode_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `pthread_t` type alias

```rust
pub type pthread_t = c_ulong;
```

`std::os::linux::raw::pthread_t`, also `std::os::unix::raw::pthread_t`. Stable since 1.8.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `blkcnt_t` type alias

```rust
pub type blkcnt_t = u64;
```

`std::os::linux::raw::blkcnt_t`, also `std::os::unix::raw::blkcnt_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `blksize_t` type alias

```rust
pub type blksize_t = u64;
```

`std::os::linux::raw::blksize_t`, also `std::os::unix::raw::blksize_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `ino_t` type alias

```rust
pub type ino_t = u64;
```

`std::os::linux::raw::ino_t`, also `std::os::unix::raw::ino_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `nlink_t` type alias

```rust
pub type nlink_t = u64;
```

`std::os::linux::raw::nlink_t`, also `std::os::unix::raw::nlink_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `off_t` type alias

```rust
pub type off_t = u64;
```

`std::os::linux::raw::off_t`, also `std::os::unix::raw::off_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

## `time_t` type alias

```rust
pub type time_t = i64;
```

`std::os::linux::raw::time_t`, also `std::os::unix::raw::time_t`. Stable since 1.1.0. Deprecated since 1.8.0: these type aliases are no longer supported by the standard library, the `libc` crate on crates.io should be used instead for the correct definitions.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/raw.rs).
