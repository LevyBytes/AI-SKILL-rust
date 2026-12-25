# `std::ascii::AsciiExt`: declaration and `Owned`

```rust
pub trait AsciiExt
```

`std::ascii::AsciiExt`.

Stable since 1.0.0. Deprecated since 1.26.0: use inherent methods instead.

Extension methods for ASCII-subset only operations.

Be aware that operations on seemingly non-ASCII characters can sometimes
have unexpected results. Consider this example:

```rust
use std::ascii::AsciiExt;

assert_eq!(AsciiExt::to_ascii_uppercase("café"), "CAFÉ");
assert_eq!(AsciiExt::to_ascii_uppercase("café"), "CAFé");
```

In the first example, the lowercased string is represented `"cafe\u{301}"`
(the last character is an acute accent [combining character](https://en.wikipedia.org/wiki/Combining_character)). Unlike the
other characters in the string, the combining character will not get mapped
to an uppercase variant, resulting in `"CAFE\u{301}"`. In the second
example, the lowercased string is represented `"caf\u{e9}"` (the last
character is a single Unicode character representing an 'e' with an acute
accent). Since the last character is defined outside the scope of ASCII,
it will not get mapped to an uppercase variant, resulting in `"CAF\u{e9}"`.

## `Owned`

```rust
type Owned
```

Required. Stable since 1.0.0. Deprecated since 1.26.0: use inherent methods instead.

Container type for copied ASCII characters.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ascii.rs#L45).
