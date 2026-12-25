# `FromStr`: the method `from_str` and the error type `Err`

## `Err`

```rust
type Err
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

The associated error which can be returned from parsing.

## `from_str`

```rust
fn from_str(s: &str) -> Result<Self, Self::Err>
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Parses a string `s` to return a value of this type.

If parsing succeeds, return the value inside [`Ok`](../result/result-enum/result-enum.md), otherwise
when the string is ill-formatted return an error specific to the
inside [`Err`](../result/result-enum/result-enum.md). The error type is specific to the implementation of the trait.

### Examples

Basic usage with [`i32`](../primitive-types/integer-types/signed-types.md), a type that implements `FromStr`:

```rust
use std::str::FromStr;

let s = "5";
let x = i32::from_str(s).unwrap();

assert_eq!(5, x);
```

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L873).
