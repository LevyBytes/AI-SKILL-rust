# `char`: `is_whitespace`

```rust
#[must_use]
pub const fn is_whitespace(self) -> bool
```

`impl char`. Stable since 1.0.0; const since 1.87.0.

Returns `true` if this `char` has the `White_Space` property.

`White_Space` is [specified](https://www.unicode.org/reports/tr44/#White_Space) in the Unicode Character Database [`PropList.txt`](https://www.unicode.org/Public/UCD/latest/ucd/PropList.txt).

## Examples

Basic usage:

```rust
assert!(' '.is_whitespace());

// line break
assert!('\n'.is_whitespace());

// a non-breaking space
assert!('\u{A0}'.is_whitespace());

assert!(!'越'.is_whitespace());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1088).
