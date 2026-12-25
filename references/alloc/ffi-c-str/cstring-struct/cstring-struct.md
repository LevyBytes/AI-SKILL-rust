# `std::ffi::c_str::CString` struct

`std::ffi::c_str::CString`, also `std::ffi::CString`, `alloc::ffi::c_str::CString`, `alloc::ffi::CString`.

```rust
pub struct CString { /* private fields */ }
```

Stable since 1.64.0.

A type representing an owned, C-compatible, nul-terminated string with no nul bytes in the
middle.

This type serves the purpose of being able to safely generate a
C-compatible string from a Rust byte slice or vector. An instance of this
type is a static guarantee that the underlying bytes contain no interior 0
bytes ("nul characters") and that the final byte is 0 ("nul terminator").

`CString` is to [`&CStr`](../../../core/ffi/cstr-struct/cstr-struct.md) as [`String`](../../string/string-struct/string-struct.md) is to [`&str`](../../../core/primitive-types/str-type/str-type.md): the former
in each pair are owned strings; the latter are borrowed
references.

## Creating a `CString`

A `CString` is created from either a byte slice or a byte vector,
or anything that implements [`Into<Vec<u8>>`](../../../core/convert/into-trait.md) (for
example, you can build a `CString` straight out of a [`String`](../../string/string-struct/string-struct.md) or
a [`&str`](../../../core/primitive-types/str-type/str-type.md), since both implement that trait).
You can create a `CString` from a literal with `CString::from(c"Text")`.

The [`CString::new`](new-from-str-and-from-vec-unchecked.md#new) method will actually check that the provided [`&[u8]`](../../../core/primitive-types/integer-types/unsigned-types.md)
does not have 0 bytes in the middle, and return an error if it
finds one.

## Extracting a raw pointer to the whole C string

`CString` implements an [`as_ptr`](../../../core/ffi/cstr-struct/as-ptr.md) method through the [`Deref`](../../../core/ops/deref-trait/deref-trait-and-example.md)
trait. This method will give you a `*const c_char` which you can
feed directly to extern functions that expect a nul-terminated
string, like C's `strdup()`. Notice that [`as_ptr`](../../../core/ffi/cstr-struct/as-ptr.md) returns a
read-only pointer; if the C code writes to it, that causes
undefined behavior.

## Extracting a slice of the whole C string

Alternatively, you can obtain a [`&[u8]`](../../../core/primitive-types/integer-types/unsigned-types.md) slice from a
`CString` with the [`CString::as_bytes`](as-bytes-and-as-bytes-with-nul.md#as_bytes) method. Slices produced in this
way do *not* contain the trailing nul terminator. This is useful
when you will be calling an extern function that takes a `*const u8` argument which is not necessarily nul-terminated, plus another
argument with the length of the string - like C's `strndup()`.
You can of course get the slice's length with its
[`len`](../../../core/primitive-types/slice-type/len-and-is-empty.md) method.

If you need a [`&[u8]`](../../../core/primitive-types/integer-types/unsigned-types.md) slice *with* the nul terminator, you
can use [`CString::as_bytes_with_nul`](as-bytes-and-as-bytes-with-nul.md#as_bytes_with_nul) instead.

Once you have the kind of slice you need (with or without a nul
terminator), you can call the slice's own
[`as_ptr`](../../../core/primitive-types/slice-type/views-and-pointers/as-ptr-and-as-mut-ptr.md) method to get a read-only raw pointer to pass to
extern functions. See the documentation for that function for a
discussion on ensuring the lifetime of the raw pointer.

## Examples

```rust,ignore
# fn main() {
use std::ffi::CString;
use std::os::raw::c_char;

extern "C" {
    fn my_printer(s: *const c_char);
}

// We are certain that our string doesn't have 0 bytes in the middle,
// so we can .expect()
let c_to_print = CString::new("Hello, world!").expect("we provided a string without NUL bytes, so CString::new should not fail");
unsafe {
    my_printer(c_to_print.as_ptr());
}
# }
```

## Safety

`CString` is intended for working with traditional C-style strings
(a sequence of non-nul bytes terminated by a single nul byte); the
primary use case for these kinds of strings is interoperating with C-like
code. Often you will need to transfer ownership to/from that external
code. It is strongly recommended that you thoroughly read through the
documentation of `CString` before use, as improper ownership management
of `CString` instances can lead to invalid memory accesses, memory leaks,
and other memory errors.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L109).
