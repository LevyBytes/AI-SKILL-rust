# `std::os::darwin::fs::MetadataExt`: `st_flags`, `st_gen`, `st_lspare` and `as_raw_stat`

## `st_flags`

```rust
fn st_flags(&self) -> u32
```

Required. Stable since 1.8.0.

## `st_gen`

```rust
fn st_gen(&self) -> u32
```

Required. Stable since 1.8.0.

## `st_lspare`

```rust
fn st_lspare(&self) -> u32
```

Required. Stable since 1.8.0.

## `as_raw_stat`

```rust
fn as_raw_stat(&self) -> &stat
```

Required. Stable since 1.1.0. Deprecated since 1.8.0: deprecated in favor of the accessor methods of this trait. Available with `cfg(any(target_os = "macos", target_os = "ios"))`.

Gain a reference to the underlying `stat` structure which contains
the raw information returned by the OS.

The contents of the returned `stat` are **not** consistent across
Unix platforms. The `os::unix::fs::MetadataExt` trait contains the
cross-Unix abstractions contained within the raw stat.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/darwin/fs.rs#L70).
