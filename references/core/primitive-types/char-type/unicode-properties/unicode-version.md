# `char`: `UNICODE_VERSION`

```rust
pub const UNICODE_VERSION: (u8, u8, u8) = crate::unicode::UNICODE_VERSION
```

`impl char`. Stable since 1.52.0.

The version of [Unicode](https://www.unicode.org/) that the Unicode parts of
`char` and `str` methods are based on.

New versions of Unicode are released regularly, and subsequently all methods
in the standard library depending on Unicode are updated. Therefore, the
behavior of some `char` and `str` methods, and the value of this constant,
change over time (within the boundaries of Unicode's [stability policies](https://www.unicode.org/policies/stability_policy.html)).
This is *not* considered to be a breaking change.

The version numbering scheme is explained in
[Section 3.1 (Version Numbering)](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G49512) of the Unicode Standard.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L110).
