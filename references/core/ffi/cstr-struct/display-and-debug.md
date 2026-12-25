# `CStr`: printing with `display`, its `Display` struct and `Debug`

## `display`

```rust
#[must_use = "this does not display the `CStr`; it returns an object that can be displayed"]
pub fn display(&self) -> Display<'_>
```

`impl CStr`. Nightly-only: `cstr_display`.

Returns an object that implements [`Display`](../../fmt/display-trait.md) for safely printing a [`CStr`](cstr-struct.md) that may
contain non-Unicode data.

Behaves as if `self` were first lossily converted to a `str`, with invalid UTF-8 presented
as the Unicode replacement character: �.

### Examples

```rust
#![feature(cstr_display)]

let cstr = c"Hello, world!";
println!("{}", cstr.display());
```

## `Debug` for `CStr`

```rust
impl Debug for CStr
```

Stable since 1.3.0.

Shows the underlying bytes as a normal string, with invalid UTF-8
presented as hex escape sequences.

## `Display` struct

```rust
pub struct Display<'a> { /* private fields */ }
```

`std::ffi::c_str::Display`, also `core::ffi::c_str::Display`. Nightly-only: `cstr_display`.

Helper struct for safely printing a [`CStr`](cstr-struct.md) with [`format!`](../../../alloc/format-macro.md) and `{}`.

A [`CStr`](cstr-struct.md) might contain non-Unicode data. This `struct` implements the
[`Display`](../../fmt/display-trait.md) trait in a way that mitigates that. It is created by the
[`display`](#display) method on [`CStr`](cstr-struct.md). This may perform lossy
conversion, depending on the platform. If you would like an implementation
which escapes the [`CStr`](cstr-struct.md) please use [`Debug`](../../fmt/debug-trait/debug-trait.md) instead.

### Examples

```rust
#![feature(cstr_display)]

let s = c"Hello, world!";
println!("{}", s.display());
```

### Trait implementations

```rust
impl Debug for Display<'_>
impl Display for Display<'_>
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L662).
