# `std::ascii::Char` enum: when to use it, and its size and alignment

## When to use this

The main advantage of this subset is that it's always valid UTF-8.  As such,
the `&[ascii::Char]` -> `&str` conversion function (as well as other related
ones) are O(1): *no* runtime checks are needed.

If you're consuming strings, you should usually handle Unicode and thus
accept `str`s, not limit yourself to `ascii::Char`s.

However, certain formats are intentionally designed to produce ASCII-only
output in order to be 8-bit-clean.  In those cases, it can be simpler and
faster to generate `ascii::Char`s instead of dealing with the variable width
properties of general UTF-8 encoded strings, while still allowing the result
to be used freely with other Rust things that deal in general `str`s.

For example, a UUID library might offer a way to produce the string
representation of a UUID as an `[ascii::Char; 36]` to avoid memory
allocation yet still allow it to be used as UTF-8 via `as_str` without
paying for validation (or needing `unsafe` code) the way it would if it
were provided as a `[u8; 36]`.

## Layout

This type is guaranteed to have a size and alignment of 1 byte.

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L61).
