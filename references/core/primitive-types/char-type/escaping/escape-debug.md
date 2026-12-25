# `char`: `escape_debug`

```rust
#[must_use = "this returns the escaped char as an iterator, without modifying the original"]
pub fn escape_debug(self) -> EscapeDebug
```

`impl char`. Stable since 1.20.0.

Returns an iterator that yields the literal escape code of a character
as `char`s.

This will escape the characters similar to the [`Debug`](../../../fmt/debug-trait/debug-trait.md) implementations
of `str` or `char`.

## Examples

As an iterator:

```rust
for c in '\n'.escape_debug() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```rust
println!("{}", '\n'.escape_debug());
```

Both are equivalent to:

```rust
println!("\\n");
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
assert_eq!('\n'.escape_debug().to_string(), "\\n");
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L549).
