# `String`: raw parts with `from_raw_parts` and `into_raw_parts`

## `into_raw_parts`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw_parts(self) -> (*mut u8, usize, usize)
```

`impl String`. Stable since 1.93.0.

Decomposes a `String` into its raw components: `(pointer, length, capacity)`.

Returns the raw pointer to the underlying data, the length of
the string (in bytes), and the allocated capacity of the data
(in bytes). These are the same arguments in the same order as
the arguments to [`from_raw_parts`](#from_raw_parts).

After calling this function, the caller is responsible for the
memory previously managed by the `String`. The only way to do
this is to convert the raw pointer, length, and capacity back
into a `String` with the [`from_raw_parts`](#from_raw_parts) function, allowing
the destructor to perform the cleanup.

If `capacity == 0`, then `pointer` may be dangling. Otherwise,
it will always be valid for reads and writes over `capacity`
bytes, and point to the start of the string.

### Examples

```rust
let s = String::from("hello");

let (ptr, len, cap) = s.into_raw_parts();

let rebuilt = unsafe { String::from_raw_parts(ptr, len, cap) };
assert_eq!(rebuilt, "hello");
```

## `from_raw_parts`

```rust
pub unsafe fn from_raw_parts(buf: *mut u8, length: usize, capacity: usize) -> String
```

`impl String`. Stable since 1.0.0.

Creates a new `String` from a pointer, a length and a capacity.

### Safety

This is highly unsafe, due to the number of invariants that aren't
checked:

* all safety requirements for [`Vec::<u8>::from_raw_parts`](../../../vec/vec-struct/raw-parts/from-raw-parts.md).
* all safety requirements for [`String::from_utf8_unchecked`](../construction/from-utf8-and-from-utf8-unchecked.md#from_utf8_unchecked).

Violating these may cause problems like corrupting the allocator's
internal data structures. For example, it is normally **not** safe to
build a `String` from a pointer to a C `char` array containing UTF-8
_unless_ you are certain that array was originally allocated by the
Rust standard library's allocator.

The ownership of `buf` is effectively transferred to the
`String` which may then deallocate, reallocate or change the
contents of memory pointed to by the pointer at will. Ensure
that nothing else uses the pointer after calling this
function.

### Examples

```rust
unsafe {
    let s = String::from("hello");

    // Deconstruct the String into parts.
    let (ptr, len, capacity) = s.into_raw_parts();

    let s = String::from_raw_parts(ptr, len, capacity);

    assert_eq!(String::from("hello"), s);
}
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L962).
