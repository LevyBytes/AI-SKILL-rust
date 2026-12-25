# `char`: `escape_unicode`

```rust
#[must_use = "this returns the escaped char as an iterator, without modifying the original"]
pub fn escape_unicode(self) -> EscapeUnicode
```

`impl char`. Stable since 1.0.0.

Returns an iterator that yields the hexadecimal Unicode escape of a
character as `char`s.

This will escape characters with the Rust syntax of the form
`\u{NNNNNN}` where `NNNNNN` is a hexadecimal representation.

## Examples

As an iterator:

```rust
for c in '❤'.escape_unicode() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", '❤'.escape_unicode());
```

Both are equivalent to:

```rust
println!("\\u{{2764}}");
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
assert_eq!('❤'.escape_unicode().to_string(), "\\u{2764}");
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L471).
