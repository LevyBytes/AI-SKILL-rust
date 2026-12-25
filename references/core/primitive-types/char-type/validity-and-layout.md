# Primitive type `char`: valid values and layout

## Validity and Layout

A `char` is a '[Unicode scalar value](https://www.unicode.org/glossary/#unicode_scalar_value)', which is any '[Unicode code point](https://www.unicode.org/glossary/#code_point)'
other than a [surrogate code point](https://www.unicode.org/glossary/#surrogate_code_point). This has a fixed numerical definition:
code points are in the range 0 to 0x10FFFF, inclusive.
Surrogate code points, used by UTF-16, are in the range 0xD800 to 0xDFFF.

No `char` may be constructed, whether as a literal or at runtime, that is not a
Unicode scalar value. Violating this rule causes undefined behavior.

```rust,compile_fail
// Each of these is a compiler error
['\u{D800}', '\u{DFFF}', '\u{110000}'];
```

```rust,should_panic
// Panics; from_u32 returns None.
char::from_u32(0xDE01).unwrap();
```

```rust,no_run
// Undefined behavior
let _ = unsafe { char::from_u32_unchecked(0x110000) };
```

Unicode scalar values are also the exact set of values that may be encoded in UTF-8. Because
`char` values are Unicode scalar values and functions may assume [incoming `str` values are
valid UTF-8](../str-type/str-type.md#invariant), it is safe to store any `char` in a `str` or read
any character from a `str` as a `char`.

The gap in valid `char` values is understood by the compiler, so in the
below example the two ranges are understood to cover the whole range of
possible `char` values and there is no error for a [non-exhaustive match](../../../book/enums-and-pattern-matching/matches-are-exhaustive.md#matches-are-exhaustive).

```rust
let c: char = 'a';
match c {
    '\0' ..= '\u{D7FF}' => false,
    '\u{E000}' ..= '\u{10FFFF}' => true,
};
```

All Unicode scalar values are valid `char` values, but not all of them represent a real
character. Many Unicode scalar values are not currently assigned to a character, but may be in
the future ("reserved"); some will never be a character ("noncharacters"); and some may be given
different meanings by different users ("private use").

`char` is guaranteed to have the same size, alignment, and function call ABI as `u32` on all
platforms.

```rust
use std::alloc::Layout;
assert_eq!(Layout::new::<char>(), Layout::new::<u32>());
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L422).
