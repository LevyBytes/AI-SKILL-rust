# `CStr`: `from_ptr`

```rust
#[must_use]
pub const unsafe fn from_ptr<'a>(ptr: *const c_char) -> &'a CStr
```

`impl CStr`. Stable since 1.0.0; const since 1.81.0.

Wraps a raw C string with a safe C string wrapper.

This function will wrap the provided `ptr` with a `CStr` wrapper, which
allows inspection and interoperation of non-owned C strings. The total
size of the terminated buffer must be smaller than [`isize::MAX`](../../primitive-types/integer-types/max.md#max) **bytes**
in memory (a restriction from [`slice::from_raw_parts`](../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md)).

## Safety

* The memory pointed to by `ptr` must contain a valid nul terminator at the
  end of the string.

* `ptr` must be [valid](../../ptr/ptr-module-validity-and-alignment.md#safety) for reads of bytes up to and including the nul terminator.
  This means in particular:

    * The entire memory range of this `CStr` must be contained within a single allocation!
    * `ptr` must be non-null even for a zero-length cstr.

* The memory referenced by the returned `CStr` must not be mutated for
  the duration of lifetime `'a`.

* The nul terminator must be within `isize::MAX` from `ptr`

> **Note**: This operation is intended to be a 0-cost cast but it is
> currently implemented with an up-front calculation of the length of
> the string. This is not guaranteed to always be the case.

## Caveat

[Choosing the lifetime of the returned slice](../../slice/from-ptr-range-function.md#caveat).

## Examples

```rust
use std::ffi::{c_char, CStr};

fn my_string() -> *const c_char {
    c"hello".as_ptr()
}

unsafe {
    let slice = CStr::from_ptr(my_string());
    assert_eq!(slice.to_str().unwrap(), "hello");
}
```

```rust
use std::ffi::{c_char, CStr};

const HELLO_PTR: *const c_char = {
    const BYTES: &[u8] = b"Hello, world!\0";
    BYTES.as_ptr().cast()
};
const HELLO: &CStr = unsafe { CStr::from_ptr(HELLO_PTR) };

assert_eq!(c"Hello, world!", HELLO);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L256).
