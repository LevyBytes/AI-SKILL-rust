# `char`: `to_titlecase`

```rust
#[must_use = "this returns the titlecased character as a new iterator, without modifying the original"]
pub fn to_titlecase(self) -> ToTitlecase
```

`impl char`. Nightly-only: `titlecase`.

Returns an iterator that yields the titlecase mapping of this `char` as one or more
`char`s.

This is usually, but not always, equivalent to the uppercase mapping
returned by [`to_uppercase()`](to-uppercase.md). Prefer this method when seeking to capitalize
Only The First Letter of a word, but use [`to_uppercase()`](to-uppercase.md) for ALL CAPS.
See [below](../char-type.md) for a thorough explanation
of the difference between the two methods.

If this `char` does not have a titlecase mapping, the iterator yields the same `char`.

If this `char` has a one-to-one titlecase mapping given by the [Unicode Character
Database](https://www.unicode.org/reports/tr44/) [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt), the iterator yields that `char`.

[Characters that expand to several `char`s, at most 3](to-lowercase.md).

This operation performs an unconditional mapping without tailoring. That is, the conversion
is independent of context and language. See [below](../char-type.md)
for more information.

In the [Unicode Standard](https://www.unicode.org/versions/latest/), Chapter 4 (Character Properties) discusses case mapping in
general and Chapter 3 (Conformance) discusses the default algorithm for case conversion.

## Examples

As an iterator:

```rust
#![feature(titlecase)]
for c in 'ß'.to_titlecase() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
#![feature(titlecase)]
println!("{}", 'ß'.to_titlecase());
```

Both are equivalent to:

```rust
println!("Ss");
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
#![feature(titlecase)]
assert_eq!('c'.to_titlecase().to_string(), "C");
assert_eq!('ა'.to_titlecase().to_string(), "ა");
assert_eq!('ǆ'.to_titlecase().to_string(), "ǅ");
assert_eq!('ᾨ'.to_titlecase().to_string(), "ᾨ");

// Sometimes the result is more than one character:
assert_eq!('ß'.to_titlecase().to_string(), "Ss");

// Characters that do not have separate cased forms
// convert into themselves.
assert_eq!('山'.to_titlecase().to_string(), "山");
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1604).
