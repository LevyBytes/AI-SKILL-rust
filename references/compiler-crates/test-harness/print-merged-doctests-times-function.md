# `test::print_merged_doctests_times` function

```rust
pub fn print_merged_doctests_times(
    args: &[String],
    total_time: f64,
    compilation_time: f64,
)
```

`test::print_merged_doctests_times`. Nightly-only: `test`.

Public API used by rustdoc to display the `total` and `compilation` times in the expected
format.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/lib.rs#L243).
