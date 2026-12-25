# `cfg!` macro

```rust
macro_rules! cfg {
    ($($cfg:tt)*) => { ... };
}
```

`std::cfg`, also `core::cfg`. Stable since 1.0.0.

Evaluates boolean combinations of configuration flags at compile-time.

In addition to the `#[cfg]` attribute, this macro is provided to allow
boolean expression evaluation of configuration flags. This frequently
leads to less duplicated code.

The syntax given to this macro is the same syntax as the [`cfg`](../../language/conditional-compilation/the-cfg-attribute.md)
attribute.

`cfg!`, unlike `#[cfg]`, does not remove any code and only evaluates to true or false. For
example, all blocks in an if/else expression need to be valid when `cfg!` is used for
the condition, regardless of what `cfg!` is evaluating.

## Examples

```rust
let my_directory = if cfg!(windows) {
    "windows-specific-directory"
} else {
    "unix-directory"
};
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1424).
