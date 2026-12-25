# `char`: `escape_default`

```rust
#[must_use = "this returns the escaped char as an iterator, without modifying the original"]
pub fn escape_default(self) -> EscapeDefault
```

`impl char`. Stable since 1.0.0.

Returns an iterator that yields the literal escape code of a character
as `char`s.

The default is chosen with a bias toward producing literals that are
legal in a variety of languages, including C++11 and similar C-family
languages. The exact rules are:

* Tab is escaped as `\t`.
* Carriage return is escaped as `\r`.
* Line feed is escaped as `\n`.
* Single quote is escaped as `\'`.
* Double quote is escaped as `\"`.
* Backslash is escaped as `\\`.
* Any character in the 'printable ASCII' range `0x20` .. `0x7e`
  inclusive is not escaped.
* All other characters are given hexadecimal Unicode escapes; see
  [`escape_unicode`](escape-unicode.md).

## Examples

As an iterator:

```rust
for c in '"'.escape_default() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", '"'.escape_default());
```

Both are equivalent to:

```rust
println!("\\\"");
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
assert_eq!('"'.escape_default().to_string(), "\\\"");
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L605).
