# `std::ffi::OsString` struct

`std::ffi::os_str::OsString`, also `std::ffi::OsString`.

```rust
pub struct OsString { /* private fields */ }
```

Stable since 1.0.0.

A type that can represent owned, mutable platform-native strings, but is
cheaply inter-convertible with Rust strings.

The need for this type arises from the fact that:

* On Unix systems, strings are often arbitrary sequences of non-zero
  bytes, in many cases interpreted as UTF-8.

* On Windows, strings are often arbitrary sequences of non-zero 16-bit
  values, interpreted as UTF-16 when it is valid to do so.

* In Rust, strings are always valid UTF-8, which may contain zeros.

`OsString` and [`OsStr`](../os-str-struct/os-str-struct.md) bridge this gap by simultaneously representing Rust
and platform-native string values, and in particular allowing a Rust string
to be converted into an "OS" string with no cost if possible. A consequence
of this is that `OsString` instances are *not* `NUL` terminated; in order
to pass to e.g., Unix system call, you should create a [`CStr`](../../../../core/ffi/cstr-struct/cstr-struct.md).

`OsString` is to [`&OsStr`](../os-str-struct/os-str-struct.md) as [`String`](../../../../alloc/string/string-struct/string-struct.md) is to [`&str`](../../../../core/primitive-types/str-type/str-type.md): the former
in each pair are owned strings; the latter are borrowed
references.

Note, `OsString` and [`OsStr`](../os-str-struct/os-str-struct.md) internally do not necessarily hold strings in
the form native to the platform; While on Unix, strings are stored as a
sequence of 8-bit values, on Windows, where strings are 16-bit value based
as just discussed, strings are also actually stored as a sequence of 8-bit
values, encoded in a less-strict variant of UTF-8. This is useful to
understand when handling capacity and length values.

## Capacity of `OsString`

Capacity uses units of UTF-8 bytes for OS strings which were created from valid unicode, and
uses units of bytes in an unspecified encoding for other contents. On a given target, all
`OsString` and `OsStr` values use the same units for capacity, so the following will work:

```rust
use std::ffi::{OsStr, OsString};

fn concat_os_strings(a: &OsStr, b: &OsStr) -> OsString {
    let mut ret = OsString::with_capacity(a.len() + b.len()); // This will allocate
    ret.push(a); // This will not allocate further
    ret.push(b); // This will not allocate further
    ret
}
```

## Creating an `OsString`

**From a Rust string**: `OsString` implements
[`From<String>`](../../../../core/convert/from-trait/from-trait-and-method.md), so you can use [`my_string.into()`](../../../../core/convert/into-trait.md) to
create an `OsString` from a normal Rust string.

**From slices:** Just like you can start with an empty Rust
[`String`](../../../../alloc/string/string-struct/string-struct.md) and then [`String::push_str`](../../../../alloc/string/string-struct/adding-text/push-and-push-str.md) some [`&str`](../../../../core/primitive-types/str-type/str-type.md)
sub-string slices into it, you can create an empty `OsString` with
the [`OsString::new`](new-with-capacity-and-default.md#new) method and then push string slices into it with the
[`OsString::push`](push.md) method.

## Extracting a borrowed reference to the whole OS string

You can use the [`OsString::as_os_str`](as-os-str.md) method to get an [`&OsStr`](../os-str-struct/os-str-struct.md) from
an `OsString`; this is effectively a borrowed reference to the
whole string.

## Conversions

See the [module's toplevel documentation about conversions](../../converting-os-strings-by-platform.md#conversions) for a discussion on
the traits which `OsString` implements for [conversions](../../converting-os-strings-by-platform.md#conversions) from/to native representations.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L94).
