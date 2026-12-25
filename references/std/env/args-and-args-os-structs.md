# `std::env`: `Args` and `ArgsOs` structs

## `Args` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Args { /* private fields */ }
```

`std::env::Args`. Stable since 1.0.0.

An iterator over the arguments of a process, yielding a [`String`](../../alloc/string/string-struct/string-struct.md) value for
each argument.

This struct is created by [`env::args()`](args-and-args-os.md#args). See its documentation
for more.

The first element is traditionally the path of the executable, but it can be
set to arbitrary text, and might not even exist. This means this property
should not be relied upon for security purposes.

### Trait implementations

```rust
impl !Send for Args
impl !Sync for Args
impl Iterator for Args
impl ExactSizeIterator for Args
impl DoubleEndedIterator for Args
impl Debug for Args
```

## `ArgsOs` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ArgsOs { /* private fields */ }
```

`std::env::ArgsOs`. Stable since 1.0.0.

An iterator over the arguments of a process, yielding an [`OsString`](../ffi/os-str/os-string-struct/os-string-struct.md) value
for each argument.

This struct is created by [`env::args_os()`](args-and-args-os.md#args_os). See its documentation
for more.

The first element is traditionally the path of the executable, but it can be
set to arbitrary text, and might not even exist. This means this property
should not be relied upon for security purposes.

### Trait implementations

```rust
impl !Send for ArgsOs
impl !Sync for ArgsOs
impl Iterator for ArgsOs
impl ExactSizeIterator for ArgsOs
impl DoubleEndedIterator for ArgsOs
impl Debug for ArgsOs
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L773).
