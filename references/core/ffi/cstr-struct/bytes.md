# `CStr`: `bytes` and the `Bytes` iterator

## `bytes`

```rust
pub fn bytes(&self) -> Bytes<'_>
```

`impl CStr`. Nightly-only: `cstr_bytes`.

Iterates over the bytes in this C string.

The returned iterator will **not** contain the trailing nul terminator
that this C string has.

### Examples

```rust
#![feature(cstr_bytes)]

assert!(c"foo".bytes().eq(*b"foo"));
```

## `Bytes` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Bytes<'a> { /* private fields */ }
```

`core::ffi::c_str::Bytes`. Nightly-only: `cstr_bytes`.

An iterator over the bytes of a [`CStr`](cstr-struct.md), without the nul terminator.

This struct is created by the [`bytes`](#bytes) method on [`CStr`](cstr-struct.md).
See its documentation for more.

### Trait implementations

```rust
impl<'a> Clone for Bytes<'a>
impl<'a> Debug for Bytes<'a>
impl Send for Bytes<'_>
impl Sync for Bytes<'_>
impl Iterator for Bytes<'_>
impl FusedIterator for Bytes<'_>
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L615).
