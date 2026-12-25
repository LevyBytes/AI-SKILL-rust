# `Result`: collecting, summing and multiplying iterators of results

## Collecting into `Result`

[`Result`](result-enum/result-enum.md) implements the [`FromIterator`](result-enum/result-enum.md) trait,
which allows an iterator over [`Result`](result-enum/result-enum.md) values to be collected into a
[`Result`](result-enum/result-enum.md) of a collection of each contained value of the original
[`Result`](result-enum/result-enum.md) values, or [`Err`](result-enum/result-enum.md) if any of the elements was [`Err`](result-enum/result-enum.md).

```rust
let v = [Ok(2), Ok(4), Err("err!"), Ok(8)];
let res: Result<Vec<_>, &str> = v.into_iter().collect();
assert_eq!(res, Err("err!"));
let v = [Ok(2), Ok(4), Ok(8)];
let res: Result<Vec<_>, &str> = v.into_iter().collect();
assert_eq!(res, Ok(vec![2, 4, 8]));
```

[`Result`](result-enum/result-enum.md) also implements the [`Product`](result-enum/result-enum.md) and
[`Sum`](result-enum/result-enum.md) traits, allowing an iterator over [`Result`](result-enum/result-enum.md) values
to provide the [`product`](../iter/iterator-trait/folding/sum-and-product.md#product) and
[`sum`](../iter/iterator-trait/folding/sum-and-product.md#sum) methods.

```rust
let v = [Err("error!"), Ok(1), Ok(2), Ok(3), Err("foo")];
let res: Result<i32, &str> = v.into_iter().sum();
assert_eq!(res, Err("error!"));
let v = [Ok(1), Ok(2), Ok(21)];
let res: Result<i32, &str> = v.into_iter().product();
assert_eq!(res, Ok(42));
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
