# `clippy::from_raw_with_void_ptr` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.67.0.

Message: creating a `Box` from a void raw pointer

## What it does

Checks if we're passing a `c_void` raw pointer to `{Box,Rc,Arc,Weak}::from_raw(_)`

## Why is this bad?

When dealing with `c_void` raw pointers in FFI, it is easy to run into the pitfall of calling `from_raw` with the `c_void` pointer.
The type signature of `Box::from_raw` is `fn from_raw(raw: *mut T) -> Box<T>`, so if you pass a `*mut c_void` you will get a `Box<c_void>` (and similarly for `Rc`, `Arc` and `Weak`).
For this to be safe, `c_void` would need to have the same memory layout as the original type, which is often not the case.

## Example

```rust,no_run
# use std::ffi::c_void;
let ptr = Box::into_raw(Box::new(42usize)) as *mut c_void;
let _ = unsafe { Box::from_raw(ptr) };
```

Use instead:

```rust,no_run
# use std::ffi::c_void;
# let ptr = Box::into_raw(Box::new(42usize)) as *mut c_void;
let _ = unsafe { Box::from_raw(ptr as *mut usize) };
```

Source: [`from_raw_with_void_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/from_raw_with_void_ptr.rs#L10).
