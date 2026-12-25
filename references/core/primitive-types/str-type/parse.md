# `str`: `parse`

```rust
pub fn parse<F: FromStr>(&self) -> Result<F, F::Err>
```

`impl str`. Stable since 1.0.0.

Parses this string slice into another type.

Because `parse` is so general, it can cause problems with type
inference. As such, `parse` is one of the few times you'll see
the syntax affectionately known as the 'turbofish': `::<>`. This
helps the inference algorithm understand specifically which type
you're trying to parse into.

`parse` can parse into any type that implements the [`FromStr`](../../str/from-str-trait.md) trait.

## Errors

Will return [`Err`](../../str/from-str-and-err.md#err) if it's not possible to parse this string slice into
the desired type.

## Examples

Basic usage:

```rust
let four: u32 = "4".parse().unwrap();

assert_eq!(4, four);
```

Using the 'turbofish' instead of annotating `four`:

```rust
let four = "4".parse::<u32>();

assert_eq!(Ok(4), four);
```

Failing to parse:

```rust
let nope = "j".parse::<u32>();

assert!(nope.is_err());
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2776).
