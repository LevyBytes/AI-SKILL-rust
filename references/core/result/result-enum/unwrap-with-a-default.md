# `Result`: `unwrap_or`, `unwrap_or_else` and `unwrap_or_default`

## `unwrap_or_default`

```rust
pub fn unwrap_or_default(self) -> T
where
    T: Default,
```

`impl<T, E> Result<T, E>`. Stable since 1.16.0; const is nightly-only: `const_result_trait_fn`.

Returns the contained [`Ok`](result-enum.md) value or a default

Consumes the `self` argument then, if [`Ok`](result-enum.md), returns the contained
value, otherwise if [`Err`](result-enum.md), returns the default value for that
type.

### Examples

Converts a string to an integer, turning poorly-formed strings
into 0 (the default value for integers). [`parse`](../../primitive-types/str-type/parse.md) converts
a string to any other type that implements [`FromStr`](../../str/from-str-trait.md), returning an
[`Err`](result-enum.md) on error.

```rust
let good_year_from_input = "1909";
let bad_year_from_input = "190blarg";
let good_year = good_year_from_input.parse().unwrap_or_default();
let bad_year = bad_year_from_input.parse().unwrap_or_default();

assert_eq!(1909, good_year);
assert_eq!(0, bad_year);
```

## `unwrap_or`

```rust
pub fn unwrap_or(self, default: T) -> T
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Returns the contained [`Ok`](result-enum.md) value or a provided default.

Arguments passed to `unwrap_or` are eagerly evaluated; if you are passing
the result of a function call, it is recommended to use [`unwrap_or_else`](#unwrap_or_else),
which is lazily evaluated.

### Examples

```rust
let default = 2;
let x: Result<u32, &str> = Ok(9);
assert_eq!(x.unwrap_or(default), 9);

let x: Result<u32, &str> = Err("error");
assert_eq!(x.unwrap_or(default), default);
```

## `unwrap_or_else`

```rust
pub fn unwrap_or_else<F>(self, op: F) -> T
where
    F: FnOnce(E) -> T,
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Returns the contained [`Ok`](result-enum.md) value or computes it from a closure.

### Examples

```rust
fn count(x: &str) -> usize { x.len() }

assert_eq!(Ok(2).unwrap_or_else(count), 2);
assert_eq!(Err("foo").unwrap_or_else(count), 3);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1264).
