# `char`: `is_lowercase` and `is_uppercase`

## `is_lowercase`

```rust
#[must_use]
pub const fn is_lowercase(self) -> bool
```

`impl char`. Stable since 1.0.0; const since 1.84.0.

Returns `true` if this `char` has the `Lowercase` property.

`Lowercase` is [described](https://www.unicode.org/versions/latest/core-spec/chapter-4/#G136255) in Chapter 4 (Character Properties) of the Unicode Standard, and
[specified](https://www.unicode.org/reports/tr44/#Lowercase) in the Unicode Character Database [`DerivedCoreProperties.txt`](https://www.unicode.org/Public/UCD/latest/ucd/DerivedCoreProperties.txt).

### Examples

Basic usage:

```rust
assert!('a'.is_lowercase());
assert!('δ'.is_lowercase());
assert!(!'A'.is_lowercase());
assert!(!'Δ'.is_lowercase());

// The various Chinese scripts and punctuation do not have case, and so:
assert!(!'中'.is_lowercase());
assert!(!' '.is_lowercase());
```

In a const context:

```rust
const CAPITAL_DELTA_IS_LOWERCASE: bool = 'Δ'.is_lowercase();
assert!(!CAPITAL_DELTA_IS_LOWERCASE);
```

## `is_uppercase`

```rust
#[must_use]
pub const fn is_uppercase(self) -> bool
```

`impl char`. Stable since 1.0.0; const since 1.84.0.

Returns `true` if this `char` has the `Uppercase` property.

`Uppercase` is [described](https://www.unicode.org/versions/latest/core-spec/chapter-4/#G136255) in Chapter 4 (Character Properties) of the Unicode Standard, and
[specified](https://www.unicode.org/reports/tr44/#Uppercase) in the Unicode Character Database [`DerivedCoreProperties.txt`](https://www.unicode.org/Public/UCD/latest/ucd/DerivedCoreProperties.txt).

### Examples

Basic usage:

```rust
assert!(!'a'.is_uppercase());
assert!(!'δ'.is_uppercase());
assert!('A'.is_uppercase());
assert!('Δ'.is_uppercase());

// The various Chinese scripts and punctuation do not have case, and so:
assert!(!'中'.is_uppercase());
assert!(!' '.is_uppercase());
```

In a const context:

```rust
const CAPITAL_DELTA_IS_UPPERCASE: bool = 'Δ'.is_uppercase();
assert!(CAPITAL_DELTA_IS_UPPERCASE);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L904).
