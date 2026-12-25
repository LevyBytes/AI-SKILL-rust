# `char`: `is_private_use` and `is_assigned`

## `is_private_use`

```rust
#[must_use]
pub const fn is_private_use(self) -> bool
```

`impl char`. Nightly-only: `char_unassigned_private_use`.

Returns `true` if this `char` has the general category for [private-use characters](https://www.unicode.org/faq/private_use#private_use).
These characters do not have an interpretation specified by Unicode; individual programs
and users are free to assign them whatever meaning they like.

Private-use characters (code points with the general category of `Co`) are [described](https://www.unicode.org/versions/latest/core-spec/chapter-23/#G19184) in Chapter 23
(Special Areas and Format Characters) of the Unicode Standard, and [specified](https://www.unicode.org/reports/tr44/#GC_Values_Table) in the
Unicode Character Database [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt). The full set of private-use characters is
`'\u{E000}'..='\u{F8FF}' | '\u{F0000}'..='\u{FFFFD}' | '\u{100000}'..='\u{10FFFD}'`,
and will never change.

## `is_assigned`

```rust
#[must_use]
pub fn is_assigned(self) -> bool
```

`impl char`. Nightly-only: `char_unassigned_private_use`.

Returns `true` if this `char` has been assigned a meaning by Unicode, as of
[`UNICODE_VERSION`](unicode-version.md).

Many of Unicode's [stability policies](https://www.unicode.org/policies/stability_policy.html) apply only to assigned characters.

Currently unassigned characters (characters for which this method returns `false`)
may have a meaning assigned in a future version of Unicode,
except for the 66 [noncharacters](https://www.unicode.org/faq/private_use.html#noncharacters) which will never be assigned a meaning.

A character is considered assigned if it is present in [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt).
Unassigned characters have general category `Cn`, as [described](https://www.unicode.org/versions/latest/core-spec/chapter-4/#G134153) in Chapter 4
(Character Properties) of the Unicode Standard.

### Examples

Basic usage:

```rust
#![feature(char_unassigned_private_use)]
assert!('γ'.is_assigned()); // once a character is assigned, it stays assigned forever
assert!(!'\u{FFFE}'.is_assigned()); // noncharacter, will never be assigned

// Not currently assigned, but may be in the future,
// so we shouldn't rely on the current status
/* assert!(!'\u{7AAAA}'.is_assigned()); */
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1148).
