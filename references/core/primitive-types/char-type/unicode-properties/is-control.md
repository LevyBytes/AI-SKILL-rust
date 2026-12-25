# `char`: `is_control`

```rust
#[must_use]
pub const fn is_control(self) -> bool
```

`impl char`. Stable since 1.0.0; const since 1.97.0.

Returns `true` if this `char` has the general category for control codes.

Control codes (code points with the general category of `Cc`) are [described](https://www.unicode.org/versions/latest/core-spec/chapter-23/#G20365) in Chapter 23
(Special Areas and Format Characters) of the Unicode Standard, and [specified](https://www.unicode.org/reports/tr44/#GC_Values_Table) in the Unicode Character
Database [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt). The full set of Unicode control codes is
`'\0'..='\x1f' | '\x7f'..='\u{9f}'`, and will never change.

## Examples

Basic usage:

```rust
assert!('\t'.is_control());
assert!('\n'.is_control());
assert!('\u{9C}'.is_control()); // STRING TERMINATOR
assert!(!'q'.is_control());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1121).
