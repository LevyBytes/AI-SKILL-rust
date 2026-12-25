# `std::ffi` module: choosing between `CString`, `CStr`, `OsString` and `OsStr`

## Representations of non-Rust strings

[`CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md) and [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md) are useful when you need to transfer
UTF-8 strings to and from languages with a C ABI, like Python.

* **From Rust to C:** [`CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md) represents an owned, C-friendly
string: it is nul-terminated, and has no internal nul characters.
Rust code can create a [`CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md) out of a normal string (provided
that the string doesn't have nul characters in the middle), and
then use a variety of methods to obtain a raw [`*mut u8`](../../core/primitive-types/integer-types/unsigned-types.md) that can
then be passed as an argument to functions which use the C
conventions for strings.

* **From C to Rust:** [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md) represents a borrowed C string; it
is what you would use to wrap a raw [`*const u8`](../../core/primitive-types/integer-types/unsigned-types.md) that you got from
a C function. A [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md) is guaranteed to be a nul-terminated array
of bytes. Once you have a [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md), you can convert it to a Rust
[`&str`](../../core/primitive-types/str-type/str-type.md) if it's valid UTF-8, or lossily convert it by adding
replacement characters.

[`OsString`](os-str/os-string-struct/os-string-struct.md) and [`OsStr`](os-str/os-str-struct/os-str-struct.md) are useful when you need to transfer
strings to and from the operating system itself, or when capturing
the output of external commands. Conversions between [`OsString`](os-str/os-string-struct/os-string-struct.md),
[`OsStr`](os-str/os-str-struct/os-str-struct.md) and Rust strings work similarly to those for [`CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md)
and [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md).

* [`OsString`](os-str/os-string-struct/os-string-struct.md) losslessly represents an owned platform string. However, this
representation is not necessarily in a form native to the platform.
In the Rust standard library, various APIs that transfer strings to/from the operating
system use [`OsString`](os-str/os-string-struct/os-string-struct.md) instead of plain strings. For example,
[`env::var_os()`](../env/var-and-var-os.md#var_os) is used to query environment variables; it
returns an [`Option<OsString>`](../../core/option/option-enum/option-enum.md). If the environment variable
exists you will get a [`Some(os_string)`](../../core/option/option-enum/option-enum.md), which you can
*then* try to convert to a Rust string. This yields a [`Result`](../../core/result/result-enum/result-enum.md), so that
your code can detect errors in case the environment variable did
not in fact contain valid Unicode data.

* [`OsStr`](os-str/os-str-struct/os-str-struct.md) losslessly represents a borrowed reference to a platform string.
However, this representation is not necessarily in a form native to the platform.
It can be converted into a UTF-8 Rust string slice in a similar way to
[`OsString`](os-str/os-string-struct/os-string-struct.md).

Source: [`ffi`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/mod.rs).
