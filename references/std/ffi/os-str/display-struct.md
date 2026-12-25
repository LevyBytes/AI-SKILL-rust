# `std::ffi::os_str` module and its `Display` struct

## `ffi::os_str` module

Module `std::ffi::os_str`. Stable since 1.87.0.

The [`OsStr`](os-str-struct/os-str-struct.md) and [`OsString`](os-string-struct/os-string-struct.md) types and associated utilities.

## `Display` struct

```rust
pub struct Display<'a> { /* private fields */ }
```

`std::ffi::os_str::Display`. Stable since 1.87.0.

Helper struct for safely printing an [`OsStr`](os-str-struct/os-str-struct.md) with [`format!`](../../../alloc/format-macro.md) and `{}`.

An [`OsStr`](os-str-struct/os-str-struct.md) might contain non-Unicode data. This `struct` implements the
[`Display`](../../../core/fmt/display-trait.md) trait in a way that mitigates that. It is created by the
[`display`](os-str-struct/display.md) method on [`OsStr`](os-str-struct/os-str-struct.md). This may perform lossy
conversion, depending on the platform. If you would like an implementation
which escapes the [`OsStr`](os-str-struct/os-str-struct.md) please use [`Debug`](../../../core/fmt/debug-trait/debug-trait.md) instead.

### Examples

```rust
use std::ffi::OsStr;

let s = OsStr::new("Hello, world!");
println!("{}", s.display());
```

### Trait implementations

```rust
impl Debug for Display<'_>
impl Display for Display<'_>
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs).
