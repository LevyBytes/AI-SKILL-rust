# `CStr`: `as_ptr`

```rust
#[must_use]
pub const fn as_ptr(&self) -> *const c_char
```

`impl CStr`. Stable since 1.0.0; const since 1.32.0.

Returns the inner pointer to this C string.

The returned pointer will be valid for as long as `self` is, and points
to a contiguous region of memory terminated with a 0 byte to represent
the end of the string.

The type of the returned pointer is
[`*const c_char`](../c-char-c-schar-and-c-uchar.md), and whether it's
an alias for `*const i8` or `*const u8` is platform-specific.

**WARNING**

The returned pointer is read-only; writing to it (including passing it
to C code that writes to it) causes undefined behavior.

It is your responsibility to make sure that the underlying memory is not
freed too early. For example, the following code will cause undefined
behavior when `ptr` is used inside the `unsafe` block:

```rust,no_run
# #![expect(dangling_pointers_from_temporaries)]
use std::ffi::{CStr, CString};

// 💀 The meaning of this entire program is undefined,
// 💀 and nothing about its behavior is guaranteed,
// 💀 not even that its behavior resembles the code as written,
// 💀 just because it contains a single instance of undefined behavior!

// 🚨 creates a dangling pointer to a temporary `CString`
// 🚨 that is deallocated at the end of the statement
let ptr = CString::new("Hi!".to_uppercase()).unwrap().as_ptr();

// without undefined behavior, you would expect that `ptr` equals:
dbg!(CStr::from_bytes_with_nul(b"HI!\0").unwrap());

// 🙏 Possibly the program behaved as expected so far,
// 🙏 and this just shows `ptr` is now garbage..., but
// 💀 this violates `CStr::from_ptr`'s safety contract
// 💀 leading to a dereference of a dangling pointer,
// 💀 which is immediate undefined behavior.
// 💀 *BOOM*, you're dead, your entire program has no meaning.
dbg!(unsafe { CStr::from_ptr(ptr) });
```

This happens because, the pointer returned by `as_ptr` does not carry any
lifetime information, and the `CString` is deallocated immediately after
the expression that it is part of has been evaluated.
To fix the problem, bind the `CString` to a local variable:

```rust
use std::ffi::{CStr, CString};

let c_str = CString::new("Hi!".to_uppercase()).unwrap();
let ptr = c_str.as_ptr();

assert_eq!(unsafe { CStr::from_ptr(ptr) }, c"HI!");
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L491).
