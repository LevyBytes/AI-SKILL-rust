# `str`: `escape_debug`

```rust
#[must_use = "this returns the escaped string as an iterator, without modifying the original"]
pub fn escape_debug(&self) -> EscapeDebug<'_>
```

`impl str`. Stable since 1.34.0.

Returns an iterator that escapes each char in `self` with [`char::escape_debug`](../../char-type/escaping/escape-debug.md).

## Examples

As an iterator:

```rust
for c in "❤\n!".escape_debug() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", "❤\n!".escape_debug());
```

Both are equivalent to:

```rust
println!("❤\\n!");
```

Using `to_string`:

```rust
assert_eq!("❤\n!".escape_debug().to_string(), "❤\\n!");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3149).
