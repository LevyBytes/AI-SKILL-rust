# `str`: `escape_unicode`

```rust
#[must_use = "this returns the escaped string as an iterator, without modifying the original"]
pub fn escape_unicode(&self) -> EscapeUnicode<'_>
```

`impl str`. Stable since 1.34.0.

Returns an iterator that escapes each char in `self` with [`char::escape_unicode`](../../char-type/escaping/escape-unicode.md).

## Examples

As an iterator:

```rust
for c in "❤\n!".escape_unicode() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", "❤\n!".escape_unicode());
```

Both are equivalent to:

```rust
println!("\\u{{2764}}\\u{{a}}\\u{{21}}");
```

Using `to_string`:

```rust
assert_eq!("❤\n!".escape_unicode().to_string(), "\\u{2764}\\u{a}\\u{21}");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3225).
