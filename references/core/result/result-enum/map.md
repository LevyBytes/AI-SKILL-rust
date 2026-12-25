# `Result`: `map`

```rust
pub fn map<U, F>(self, op: F) -> Result<U, E>
where
    F: FnOnce(T) -> U,
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Maps a `Result<T, E>` to `Result<U, E>` by applying a function to a
contained [`Ok`](result-enum.md) value, leaving an [`Err`](result-enum.md) value untouched.

This function can be used to compose the results of two functions.

## Examples

Print the numbers on each line of a string multiplied by two.

```rust
let line = "1\n2\n3\n4\n";

for num in line.lines() {
    match num.parse::<i32>().map(|i| i * 2) {
        Ok(n) => println!("{n}"),
        Err(..) => {}
    }
}
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L832).
