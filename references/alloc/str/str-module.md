# `alloc::str` module

## `str` module

Module `std::str`, also `alloc::str`. Stable since 1.0.0.

Utilities for the `str` primitive type.

*[See also the `str` primitive type](../../core/primitive-types/str-type/str-type.md).*

## `from_boxed_utf8_unchecked`

```rust
#[must_use]
pub unsafe fn from_boxed_utf8_unchecked(v: Box<[u8]>) -> Box<str>
```

`std::str::from_boxed_utf8_unchecked`, also `alloc::str::from_boxed_utf8_unchecked`. Stable since 1.20.0.

Converts a boxed slice of bytes to a boxed string slice without checking
that the string contains valid UTF-8.

### Safety

* The provided bytes must contain a valid UTF-8 sequence.

### Examples

```rust
let smile_utf8 = Box::new([226, 152, 186]);
let smile = unsafe { std::str::from_boxed_utf8_unchecked(smile_utf8) };

assert_eq!("☺", &*smile);
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs).
