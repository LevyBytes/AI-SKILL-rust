# `str`: slicing with `[..]` and `[begin..end]`

## `SliceIndex<str>` for `RangeFull`

```rust
impl SliceIndex<str> for RangeFull
```

Stable since 1.20.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[..]` or `&mut self[..]`.

Returns a slice of the whole string, i.e., returns `&self` or `&mut self`. Equivalent to `&self[0 .. len]` or `&mut self[0 .. len]`. Unlike
other indexing operations, this can never panic.

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

Equivalent to `&self[0 .. len]` or `&mut self[0 .. len]`.

## `SliceIndex<str>` for `Range<usize>`

```rust
impl SliceIndex<str> for Range<usize>
```

Stable since 1.20.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[begin .. end]` or `&mut self[begin .. end]`.

Returns a slice of the given string from the byte range
[`begin`, `end`).

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

### Panics

Panics if `begin` or `end` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `begin > end`, or if
`end > len`.

### Examples

```rust
let s = "Löwe 老虎 Léopard";
assert_eq!(&s[0 .. 1], "L");

assert_eq!(&s[1 .. 9], "öwe 老");

// these will panic:
// byte 2 lies within `ö`:
// &s[2 ..3];

// byte 8 lies within `老`
// &s[1 .. 8];

// byte 100 is outside the string
// &s[3 .. 100];
```

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L95).
