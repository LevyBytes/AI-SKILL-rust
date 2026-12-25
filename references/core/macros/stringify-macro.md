# `stringify!` macro

```rust
macro_rules! stringify {
    ($($t:tt)*) => { ... };
}
```

`std::stringify`, also `core::stringify`. Stable since 1.0.0.

Stringifies its arguments.

This macro will yield an expression of type `&'static str` which is the
stringification of all the tokens passed to the macro. No restrictions
are placed on the syntax of the macro invocation itself.

Note that the expanded results of the input tokens may change in the
future. You should be careful if you rely on the output.

## Examples

```rust
let one_plus_one = stringify!(1 + 1);
assert_eq!(one_plus_one, "1 + 1");
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1285).
