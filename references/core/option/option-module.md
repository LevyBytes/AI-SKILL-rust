# `std::option` module: what `Option` is used for

Module `std::option`, also `core::option`.

Stable since 1.0.0.

Optional values.

Type [`Option`](option-enum/option-enum.md) represents an optional value: every [`Option`](option-enum/option-enum.md)
is either [`Some`](option-enum/option-enum.md) and contains a value, or [`None`](option-enum/option-enum.md), and
does not. [`Option`](option-enum/option-enum.md) types are very common in Rust code, as
they have a number of uses:

* Initial values
* Return values for functions that are not defined
  over their entire input range (partial functions)
* Return value for otherwise reporting simple errors, where [`None`](option-enum/option-enum.md) is
  returned on error
* Optional struct fields
* Struct fields that can be loaned or "taken"
* Optional function arguments
* Nullable pointers
* Swapping things out of difficult situations

[`Option`](option-enum/option-enum.md)s are commonly paired with pattern matching to query the presence
of a value and take action, always accounting for the [`None`](option-enum/option-enum.md) case.

```rust
fn divide(numerator: f64, denominator: f64) -> Option<f64> {
    if denominator == 0.0 {
        None
    } else {
        Some(numerator / denominator)
    }
}

// The return value of the function is an option
let result = divide(2.0, 3.0);

// Pattern match to retrieve the value
match result {
    // The division was valid
    Some(x) => println!("Result: {x}"),
    // The division was invalid
    None    => println!("Cannot divide by 0"),
}
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
