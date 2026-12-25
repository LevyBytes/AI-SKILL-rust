# `str`: slicing with `[begin..=end]` and `[..=end]`

## `SliceIndex<str>` for `RangeInclusive<usize>`

```rust
impl SliceIndex<str> for RangeInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[begin ..= end]` or `&mut self[begin ..= end]`.

Returns a slice of the given string from the byte range
[`begin`, `end`]. Equivalent to `&self [begin .. end + 1]` or `&mut self[begin .. end + 1]`, except if `end` has the maximum value for
`usize`.

This operation is *O*(1).

### Panics

Panics if `begin` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `end` does not point
to the ending byte offset of a character (`end + 1` is either a starting
byte offset or equal to `len`), if `begin > end`, or if `end >= len`.

## `SliceIndex<str>` for `RangeToInclusive<usize>`

```rust
impl SliceIndex<str> for RangeToInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[..= end]` or `&mut self[..= end]`.

Returns a slice of the given string from the byte range \[0, `end`\].
Equivalent to `&self [0 .. end + 1]`, except if `end` has the maximum
value for `usize`.

This operation is *O*(1).

### Panics

Panics if `end` does not point to the ending byte offset of a character
(`end + 1` is either a starting byte offset as defined by
`is_char_boundary`, or equal to `len`), or if `end >= len`.

## `SliceIndex<str>` for `RangeToInclusive<usize>`

```rust
impl SliceIndex<str> for RangeToInclusive<usize>
```

Stable since 1.96.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[..= last]` or `&mut self[..= last]`.

Returns a slice of the given string from the byte range \[0, `last`\].
Equivalent to `&self [0 .. last + 1]`, except if `last` has the maximum
value for `usize`.

This operation is *O*(1).

### Panics

Panics if `last` does not point to the ending byte offset of a character
(`last + 1` is either a starting byte offset as defined by
`is_char_boundary`, or equal to `len`), or if `last >= len`.

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L619).
