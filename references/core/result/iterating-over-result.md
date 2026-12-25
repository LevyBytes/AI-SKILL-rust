# `Result`: using it as an iterator

## Iterating over `Result`

A [`Result`](result-enum/result-enum.md) can be iterated over. This can be helpful if you need an
iterator that is conditionally empty. The iterator will either produce
a single value (when the [`Result`](result-enum/result-enum.md) is [`Ok`](result-enum/result-enum.md)), or produce no values
(when the [`Result`](result-enum/result-enum.md) is [`Err`](result-enum/result-enum.md)). For example, [`into_iter`](result-enum/iter-iter-mut-and-into-iterator.md) acts like
[`once(v)`](../iter/sources/once-function-and-struct.md#once) if the [`Result`](result-enum/result-enum.md) is [`Ok(v)`](result-enum/result-enum.md), and like [`empty()`](../iter/sources/empty-function-and-struct.md#empty) if the
[`Result`](result-enum/result-enum.md) is [`Err`](result-enum/result-enum.md).

Iterators over [`Result<T, E>`](result-enum/result-enum.md) come in three types:

* [`into_iter`](result-enum/iter-iter-mut-and-into-iterator.md) consumes the [`Result`](result-enum/result-enum.md) and produces the contained
  value
* [`iter`](result-enum/iter-iter-mut-and-into-iterator.md#iter) produces an immutable reference of type `&T` to the
  contained value
* [`iter_mut`](result-enum/iter-iter-mut-and-into-iterator.md#iter_mut) produces a mutable reference of type `&mut T` to the
  contained value

See [Iterating over `Option`](../option/iterating-over-option.md#iterating-over-option) for examples of how this can be useful.

You might want to use an iterator chain to do multiple instances of an
operation that can fail, but would like to ignore failures while
continuing to process the successful results. In this example, we take
advantage of the iterable nature of [`Result`](result-enum/result-enum.md) to select only the
[`Ok`](result-enum/result-enum.md) values using [`flatten`](../iter/iterator-trait/adapting/flatten.md).

```rust
# use std::str::FromStr;
let mut results = vec![];
let mut errs = vec![];
let nums: Vec<_> = ["17", "not a number", "99", "-27", "768"]
   .into_iter()
   .map(u8::from_str)
   // Save clones of the raw `Result` values to inspect
   .inspect(|x| results.push(x.clone()))
   // Challenge: explain how this captures only the `Err` values
   .inspect(|x| errs.extend(x.clone().err()))
   .flatten()
   .collect();
assert_eq!(errs.len(), 3);
assert_eq!(nums, [17, 99]);
println!("results {results:?}");
println!("errs {errs:?}");
println!("nums {nums:?}");
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
