# `std::path`: `MAIN_SEPARATOR`, `SEPARATORS`, their `_STR` forms and `is_separator`

## `is_separator`

```rust
#[must_use]
pub fn is_separator(c: char) -> bool
```

`std::path::is_separator`. Stable since 1.0.0; const is nightly-only: `const_path_separators`.

Determines whether the character is one of the permitted path
separators for the current platform.

### Examples

```rust
use std::path;

assert!(path::is_separator('/')); // '/' works for both Unix and Windows
assert!(!path::is_separator('❤'));
```

## `SEPARATORS`

```rust
pub const SEPARATORS: &[char] = crate::sys::path::SEPARATORS;
```

`std::path::SEPARATORS`. Nightly-only: `const_path_separators`.

All path separators recognized on the current platform, represented as [`char`](../../core/primitive-types/char-type/char-type.md)s; for example,
this is `&['/'][..]` on Unix and `&['\\', '/'][..]` on Windows. The [primary
separator](#main_separator) is always element 0 of the slice.

## `SEPARATORS_STR`

```rust
pub const SEPARATORS_STR: &[&str] = crate::sys::path::SEPARATORS_STR;
```

`std::path::SEPARATORS_STR`. Nightly-only: `const_path_separators`.

All path separators recognized on the current platform, represented as [`&str`](../../core/primitive-types/str-type/str-type.md)s; for example,
this is `&["/"][..]` on Unix and `&["\\", "/"][..]` on Windows. The [primary
separator](#main_separator_str) is always element 0 of the slice.

## `MAIN_SEPARATOR`

```rust
pub const MAIN_SEPARATOR: char = '\\';
```

`std::path::MAIN_SEPARATOR`. Stable since 1.0.0.

The primary separator of path components for the current platform, represented as a [`char`](../../core/primitive-types/char-type/char-type.md);
for example, this is `'/'` on Unix and `'\\'` on Windows.

## `MAIN_SEPARATOR_STR`

```rust
pub const MAIN_SEPARATOR_STR: &str;
```

`std::path::MAIN_SEPARATOR_STR`. Stable since 1.68.0.

The primary separator of path components for the current platform, represented as a [`&str`](../../core/primitive-types/str-type/str-type.md);
for example, this is `"/"` on Unix and `"\\"` on Windows.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L271).
