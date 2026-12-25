# `clippy::tests_outside_test_module` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.70.0.

Message: A test function is outside the testing module.

## What it does

Triggers when a testing function (marked with the `#[test]` attribute) isn't inside a testing module
(marked with `#[cfg(test)]`).

## Why restrict this?

The idiomatic (and more performant) way of writing tests is inside a testing module (flagged with `#[cfg(test)]`),
having test functions outside of this module is confusing and may lead to them being "hidden".

## Example

```rust,no_run
#[test]
fn my_cool_test() {
    // [...]
}

#[cfg(test)]
mod tests {
    // [...]
}

```

Use instead:

```rust,no_run
#[cfg(test)]
mod tests {
    #[test]
    fn my_cool_test() {
        // [...]
    }
}
```

Source: [`tests_outside_test_module.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/tests_outside_test_module.rs#L9).
