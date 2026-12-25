# `CString`: `from_raw`

```rust
#[must_use = "call `drop(from_raw(ptr))` if you intend to drop the `CString`"]
pub unsafe fn from_raw(ptr: *mut c_char) -> CString
```

`impl CString`. Stable since 1.4.0.

Retakes ownership of a `CString` that was transferred to C via
[`CString::into_raw`](into-raw.md).

Additionally, the length of the string will be recalculated from the pointer.

## Safety

This should only ever be called with a pointer that was earlier
obtained by calling [`CString::into_raw`](into-raw.md), and the memory it points to must not be accessed
through any other pointer during the lifetime of reconstructed `CString`.
Other usage (e.g., trying to take ownership of a string that was allocated by foreign code)
is likely to lead to undefined behavior or allocator corruption.

This function does not validate ownership of the raw pointer's memory.
A double-free may occur if the function is called twice on the same raw pointer.
Additionally, the caller must ensure the pointer is not dangling.

It should be noted that the length isn't just "recomputed," but that
the recomputed length must match the original length from the
[`CString::into_raw`](into-raw.md) call. This means the [`CString::into_raw`](into-raw.md)/`from_raw`
methods should not be used when passing the string to C functions that can
modify the string's length.

> **Note:** If you need to borrow a string that was allocated by
> foreign code, use [`CStr`](../../../core/ffi/cstr-struct/cstr-struct.md). If you need to take ownership of
> a string that was allocated by foreign code, you will need to
> make your own provisions for freeing it appropriately, likely
> with the foreign code's API to do that.

## Examples

Creates a `CString`, pass ownership to an `extern` function (via raw pointer), then retake
ownership with `from_raw`:

```rust,ignore
use std::ffi::CString;
use std::os::raw::c_char;

extern "C" {
    fn some_extern_function(s: *mut c_char);
}

let c_string = CString::from(c"Hello!");
let raw = c_string.into_raw();
unsafe {
    some_extern_function(raw);
    let c_string = CString::from_raw(raw);
}
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L406).
