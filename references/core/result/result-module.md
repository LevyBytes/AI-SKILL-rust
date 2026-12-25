# `std::result` module: returning and matching errors

Module `std::result`, also `core::result`.

Stable since 1.0.0.

Error handling with the `Result` type.

[`Result<T, E>`](result-enum/result-enum.md) is the type used for returning and propagating
errors. It is an enum with the variants, [`Ok(T)`](result-enum/result-enum.md), representing
success and containing a value, and [`Err(E)`](result-enum/result-enum.md), representing error
and containing an error value.

```rust
# #[allow(dead_code)]
enum Result<T, E> {
   Ok(T),
   Err(E),
}
```

Functions return [`Result`](result-enum/result-enum.md) whenever errors are expected and
recoverable. In the `std` crate, [`Result`](result-enum/result-enum.md) is most prominently used
for [I/O](../../std/io/readers-and-writers.md).

A simple function returning [`Result`](result-enum/result-enum.md) might be
defined and used like so:

```rust
#[derive(Debug)]
enum Version { Version1, Version2 }

fn parse_version(header: &[u8]) -> Result<Version, &'static str> {
    match header.get(0) {
        None => Err("invalid header length"),
        Some(&1) => Ok(Version::Version1),
        Some(&2) => Ok(Version::Version2),
        Some(_) => Err("invalid version"),
    }
}

let version = parse_version(&[1, 2, 3, 4]);
match version {
    Ok(v) => println!("working with version: {v:?}"),
    Err(e) => println!("error parsing header: {e:?}"),
}
```

Pattern matching on [`Result`](result-enum/result-enum.md)s is clear and straightforward for
simple cases, but [`Result`](result-enum/result-enum.md) comes with some convenience methods
that make working with it more succinct.

```rust
// The `is_ok` and `is_err` methods do what they say.
let good_result: Result<i32, i32> = Ok(10);
let bad_result: Result<i32, i32> = Err(10);
assert!(good_result.is_ok() && !good_result.is_err());
assert!(bad_result.is_err() && !bad_result.is_ok());

// `map` and `map_err` consume the `Result` and produce another.
let good_result: Result<i32, i32> = good_result.map(|i| i + 1);
let bad_result: Result<i32, i32> = bad_result.map_err(|i| i - 1);
assert_eq!(good_result, Ok(11));
assert_eq!(bad_result, Err(9));

// Use `and_then` to continue the computation.
let good_result: Result<bool, i32> = good_result.and_then(|i| Ok(i == 11));
assert_eq!(good_result, Ok(true));

// Use `or_else` to handle the error.
let bad_result: Result<i32, i32> = bad_result.or_else(|i| Ok(i + 20));
assert_eq!(bad_result, Ok(29));

// Consume the result and return the contents with `unwrap`.
let final_awesome_result = good_result.unwrap();
assert!(final_awesome_result)
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
