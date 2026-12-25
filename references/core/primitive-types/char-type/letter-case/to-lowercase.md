# `char`: `to_lowercase`

```rust
#[must_use = "this returns the lowercased character as a new iterator, without modifying the original"]
pub fn to_lowercase(self) -> ToLowercase
```

`impl char`. Stable since 1.0.0.

Returns an iterator that yields the lowercase mapping of this `char` as one or more
`char`s.

If this `char` does not have a lowercase mapping, the iterator yields the same `char`.

If this `char` has a one-to-one lowercase mapping given by the [Unicode Character
Database](https://www.unicode.org/reports/tr44/) [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt), the iterator yields that `char`.

If this `char` expands to multiple `char`s, the iterator yields the `char`s given by
[`SpecialCasing.txt`](https://www.unicode.org/Public/UCD/latest/ucd/SpecialCasing.txt). The maximum number of `char`s in a case mapping is 3.

This operation performs an unconditional mapping without tailoring. That is, the conversion
is independent of context and language. See [below](../char-type.md)
for more information.

In the [Unicode Standard](https://www.unicode.org/versions/latest/), Chapter 4 (Character Properties) discusses case mapping in
general and Chapter 3 (Conformance) discusses the default algorithm for case conversion.

## Examples

As an iterator:

```rust
for c in 'İ'.to_lowercase() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", 'İ'.to_lowercase());
```

Both are equivalent to:

```rust
println!("i\u{307}");
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
assert_eq!('C'.to_lowercase().to_string(), "c");

// Sometimes the result is more than one character:
assert_eq!('İ'.to_lowercase().to_string(), "i\u{307}");

// Characters that do not have both uppercase and lowercase
// convert into themselves.
assert_eq!('山'.to_lowercase().to_string(), "山");
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1425).
