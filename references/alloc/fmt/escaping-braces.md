# `std::fmt`: escaping `{` and `}`

## Escaping

The literal characters `{` and `}` may be included in a string by preceding
them with the same character. For example, the `{` character is escaped with
`{{` and the `}` character is escaped with `}}`.

```rust
assert_eq!(format!("Hello {{}}"), "Hello {}");
assert_eq!(format!("{{ Hello"), "{ Hello");
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
