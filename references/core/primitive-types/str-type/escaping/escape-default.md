# `str`: `escape_default`

```rust
#[must_use = "this returns the escaped string as an iterator, without modifying the original"]
pub fn escape_default(&self) -> EscapeDefault<'_>
```

`impl str`. Stable since 1.34.0.

Returns an iterator that escapes each char in `self` with [`char::escape_default`](../../char-type/escaping/escape-default.md).

## Examples

As an iterator:

```rust
for c in "❤\n!".escape_default() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", "❤\n!".escape_default());
```

Both are equivalent to:

```rust
println!("\\u{{2764}}\\n!");
```

Using `to_string`:

```rust
assert_eq!("❤\n!".escape_default().to_string(), "\\u{2764}\\n!");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3187).
