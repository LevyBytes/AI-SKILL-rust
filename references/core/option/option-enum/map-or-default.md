# `Option`: `map_or_default`

```rust
pub fn map_or_default<U, F>(self, f: F) -> U
where
    U: Default,
    F: FnOnce(T) -> U,
```

`impl<T> Option<T>`. Stable since 1.98.0; const is nightly-only: `const_option_ops`.

Maps an `Option<T>` to a `U` by applying function `f` to the contained
value if the option is [`Some`](option-enum.md), otherwise if [`None`](option-enum.md), returns the
[default value](../../default-trait/implementing-default.md#default) for the type `U`.

## Examples

```rust
let x: Option<&str> = Some("hi");
let y: Option<&str> = None;

assert_eq!(x.map_or_default(|x| x.len()), 2);
assert_eq!(y.map_or_default(|y| y.len()), 0);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1300).
