# `Result`: collecting with `FromIterator`

```rust
impl<T, E, V: FromIterator<T>> FromIterator<Result<T, E>> for Result<V, E> {
    fn from_iter<I: IntoIterator<Item = Result<T, E>>>(iter: I) -> Result<V, E>;
}
```

Stable since 1.0.0.

Takes each element in the `Iterator`: if it is an `Err`, no further
elements are taken, and the `Err` is returned. Should no `Err` occur, a
container with the values of each `Result` is returned.

Here is an example which increments every integer in a vector,
checking for overflow:

```rust
let v = vec![1, 2];
let res: Result<Vec<u32>, &'static str> = v.iter().map(|x: &u32|
    x.checked_add(1).ok_or("Overflow!")
).collect();
assert_eq!(res, Ok(vec![2, 3]));
```

Here is another example that tries to subtract one from another list
of integers, this time checking for underflow:

```rust
let v = vec![1, 2, 0];
let res: Result<Vec<u32>, &'static str> = v.iter().map(|x: &u32|
    x.checked_sub(1).ok_or("Underflow!")
).collect();
assert_eq!(res, Err("Underflow!"));
```

Here is a variation on the previous example, showing that no
further elements are taken from `iter` after the first `Err`.

```rust
let v = vec![3, 2, 1, 10];
let mut shared = 0;
let res: Result<Vec<u32>, &'static str> = v.iter().map(|x: &u32| {
    shared += x;
    x.checked_sub(2).ok_or("Underflow!")
}).collect();
assert_eq!(res, Err("Underflow!"));
assert_eq!(shared, 6);
```

Since the third element caused an underflow, no further elements were taken,
so the final value of `shared` is 6 (= `3 + 2 + 1`), not 16.

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L2114).
