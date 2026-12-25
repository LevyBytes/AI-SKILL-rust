# `clippy::manual_c_str_literals` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.78.0.

Message: creating a `CStr` through functions when `c""` literals can be used

## What it does

Checks for the manual creation of C strings (a string with a `NUL` byte at the end), either
through one of the `CStr` constructor functions, or more plainly by calling `.as_ptr()`
on a (byte) string literal with a hardcoded `\0` byte at the end.

## Why is this bad?

This can be written more concisely using `c"str"` literals and is also less error-prone,
because the compiler checks for interior `NUL` bytes and the terminating `NUL` byte is inserted automatically.

## Example

```rust,no_run
# use std::ffi::CStr;
# mod libc { pub unsafe fn puts(_: *const std::ffi::c_char) {} }
fn needs_cstr(_: &CStr) {}

needs_cstr(CStr::from_bytes_with_nul(b"Hello\0").unwrap());
unsafe { libc::puts("World\0".as_ptr().cast()) }
```

Use instead:

```rust,no_run
# use std::ffi::CStr;
# mod libc { pub unsafe fn puts(_: *const std::ffi::c_char) {} }
fn needs_cstr(_: &CStr) {}

needs_cstr(c"Hello");
unsafe { libc::puts(c"World".as_ptr()) }
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1768).
