# `&String` as a `Pattern`

```rust
impl<'b> Pattern for &'b String
```

Nightly-only: `pattern`.

A convenience impl that delegates to the impl for `&str`.

## Examples

```rust
assert_eq!(String::from("Hello world").find("world"), Some(6));
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2695).
