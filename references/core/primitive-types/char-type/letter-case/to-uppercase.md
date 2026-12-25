# `char`: `to_uppercase`

```rust
#[must_use = "this returns the uppercased character as a new iterator, without modifying the original"]
pub fn to_uppercase(self) -> ToUppercase
```

`impl char`. Stable since 1.0.0.

Returns an iterator that yields the uppercase mapping of this `char` as one or more
`char`s.

Prefer this method when converting a word into ALL CAPS, but consider [`to_titlecase()`](to-titlecase.md)
instead if you seek to capitalize Only The First Letter. See that method's documentation
for more information on the difference between the two.

If this `char` does not have an uppercase mapping, the iterator yields the same `char`.

If this `char` has a one-to-one uppercase mapping given by the [Unicode Character
Database](https://www.unicode.org/reports/tr44/) [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt), the iterator yields that `char`.

[Characters that expand to several `char`s, at most 3](to-lowercase.md).

This operation performs an unconditional mapping without tailoring. That is, the conversion
is independent of context and language. See [below](../char-type.md)
for more information.

In the [Unicode Standard](https://www.unicode.org/versions/latest/), Chapter 4 (Character Properties) discusses case mapping in
general and Chapter 3 (Conformance) discusses the default algorithm for case conversion.

## Examples

`'ﬅ'` (U+FB05) is a single Unicode code point (a ligature) that maps to "ST" in uppercase.

As an iterator:

```rust
for c in 'ﬅ'.to_uppercase() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", 'ﬅ'.to_uppercase());
```

Both are equivalent to:

```rust
println!("ST");
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
assert_eq!('c'.to_uppercase().to_string(), "C");
assert_eq!('ა'.to_uppercase().to_string(), "Ა");
assert_eq!('ǆ'.to_uppercase().to_string(), "Ǆ");

// Sometimes the result is more than one character:
assert_eq!('ﬅ'.to_uppercase().to_string(), "ST");
assert_eq!('ᾨ'.to_uppercase().to_string(), "ὨΙ");

// Characters that do not have both uppercase and lowercase
// convert into themselves.
assert_eq!('山'.to_uppercase().to_string(), "山");
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1714).
