# `for_loops_over_fallibles` lint (warn by default)

The `for_loops_over_fallibles` lint checks for `for` loops over `Option` or `Result` values.

## Example

```rust
let opt = Some(1);
for x in opt { /* ... */}
```

This will produce:

```text
warning: for loop over an `Option`. This is more readably written as an `if let` statement
 --> lint_example.rs:3:10
  |
3 | for x in opt { /* ... */}
  |          ^^^
  |
  = note: `#[warn(for_loops_over_fallibles)]` on by default
help: to check pattern in a loop use `while let`
  |
3 - for x in opt { /* ... */}
3 + while let Some(x) = opt { /* ... */}
  |
help: consider using `if let` to clear intent
  |
3 - for x in opt { /* ... */}
3 + if let Some(x) = opt { /* ... */}
  |
```

## Explanation

Both `Option` and `Result` implement `IntoIterator` trait, which allows using them in a `for` loop.
`for` loop over `Option` or `Result` will iterate either 0 (if the value is `None`/`Err(_)`)
or 1 time (if the value is `Some(_)`/`Ok(_)`). This is not very useful and is more clearly expressed
via `if let`.

`for` loop can also be accidentally written with the intention to call a function multiple times,
while the function returns `Some(_)`, in these cases `while let` loop should be used instead.

The "intended" use of `IntoIterator` implementations for `Option` and `Result` is passing them to
generic code that expects something implementing `IntoIterator`. For example using `.chain(option)`
to optionally add a value to an iterator.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#for-loops-over-fallibles).
