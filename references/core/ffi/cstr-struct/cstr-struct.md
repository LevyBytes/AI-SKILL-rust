# `std::ffi::CStr` struct and the `core::ffi::c_str` module

## `std::ffi::c_str::CStr` struct

```rust
#[repr(transparent)]
pub struct CStr { /* private fields */ }
```

`std::ffi::c_str::CStr`, also `std::ffi::CStr`, `core::ffi::c_str::CStr`, `core::ffi::CStr`.

Stable since 1.64.0.

A dynamically-sized view of a C string.

The type `&CStr` represents a reference to a borrowed nul-terminated
array of bytes. It can be constructed safely from a [`&[u8]`](../../primitive-types/integer-types/unsigned-types.md)
slice, or unsafely from a raw `*const c_char`. It can be expressed as a
literal in the form `c"Hello world"`.

The `&CStr` can then be converted to a Rust [`&str`](../../primitive-types/str-type/str-type.md) by performing
UTF-8 validation, or into an owned `CString`.

`&CStr` is to `CString` as [`&str`](../../primitive-types/str-type/str-type.md) is to `String`: the former
in each pair are borrowing references; the latter are owned
strings.

Note that this structure does **not** have a guaranteed layout (the `repr(transparent)`
notwithstanding) and should not be placed in the signatures of FFI functions.
Instead, safe wrappers of FFI functions may leverage [`CStr::as_ptr`](as-ptr.md) and the unsafe
[`CStr::from_ptr`](from-ptr.md) constructor to provide a safe interface to other consumers.

### Examples

Inspecting a foreign C string:

```rust
use std::ffi::CStr;
use std::os::raw::c_char;

# /* Extern functions are awkward in doc comments - fake it instead
extern "C" { fn my_string() -> *const c_char; }
# */ unsafe extern "C" fn my_string() -> *const c_char { c"hello".as_ptr() }

unsafe {
    let slice = CStr::from_ptr(my_string());
    println!("string buffer size without nul terminator: {}", slice.to_bytes().len());
}
```

Passing a Rust-originating C string:

```rust
use std::ffi::CStr;
use std::os::raw::c_char;

fn work(data: &CStr) {
    unsafe extern "C" fn work_with(s: *const c_char) {}
    unsafe { work_with(data.as_ptr()) }
}

let s = c"Hello world!";
work(&s);
```

Converting a foreign C string into a Rust `String`:

```rust
use std::ffi::CStr;
use std::os::raw::c_char;

# /* Extern functions are awkward in doc comments - fake it instead
extern "C" { fn my_string() -> *const c_char; }
# */ unsafe extern "C" fn my_string() -> *const c_char { c"hello".as_ptr() }

fn my_string_safe() -> String {
    let cstr = unsafe { CStr::from_ptr(my_string()) };
    // Get a copy-on-write Cow<'_, str>, then extract the
    // allocated String (or allocate a fresh one if needed).
    cstr.to_string_lossy().into_owned()
}

println!("string: {}", my_string_safe());
```

## `core::ffi::c_str` module

Module `core::ffi::c_str`. Stable since 1.88.0.

`CStr` and its related types.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L104).
