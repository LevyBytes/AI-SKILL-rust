# `clippy::strlen_on_c_strings` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.55.0.

Message: using `libc::strlen` on a `CString` or `CStr` value, while `count_bytes()` can be used instead

## What it does

Checks for usage of `libc::strlen` on a `CString` or `CStr` value,
and suggest calling `count_bytes()` instead.

## Why is this bad?

libc::strlen is an unsafe function, which we don't need to call
if all we want to know is the length of the c-string.

## Example

```rust,ignore
use std::ffi::CString;
let cstring = CString::new("foo").expect("CString::new failed");
let len = unsafe { libc::strlen(cstring.as_ptr()) };
```

Use instead:

```rust,no_run
use std::ffi::CString;
let cstring = CString::new("foo").expect("CString::new failed");
let len = cstring.count_bytes();
```

Source: [`strlen_on_c_strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/strlen_on_c_strings.rs#L13).
