# `OsStr`: `split_at` and `split_at_checked`

## `split_at`

```rust
pub fn split_at(&self, mid: usize) -> (&OsStr, &OsStr)
```

`impl OsStr`. Nightly-only: `os_str_split_at`.

Divides one string slice into two at an index.

The two slices returned go from the start of the string slice to `mid`, and from `mid` to the end of the string slice.

The argument, `mid`, should be a byte offset from the start of the string.
It must also be on a valid `OsStr` boundary.
See [`split_at_checked`](#split_at_checked) for the definition of a valid boundary.

Panics

Panics if `mid` is not on a valid boundary, or if it is past the end of the last code point of the string slice.
For a non-panicking alternative see [`split_at_checked`](#split_at_checked).

## `split_at_checked`

```rust
pub fn split_at_checked(&self, mid: usize) -> Option<(&OsStr, &OsStr)>
```

`impl OsStr`. Nightly-only: `os_str_split_at`.

Divides one string slice into two at an index.

The two slices returned go from the start of the string slice to `mid`, and from `mid` to the end of the string slice.

The argument, `mid`, should be a valid byte offset from the start of the string.
It must also be on a valid `OsStr` boundary.
The method returns `None` if that’s not the case.
A valid `OsStr` boundary is one of:

- The start of the string
- The end of the string
- The start of a valid non-empty UTF-8 substring
- Immediately follows a valid non-empty UTF-8 substring

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1064).
