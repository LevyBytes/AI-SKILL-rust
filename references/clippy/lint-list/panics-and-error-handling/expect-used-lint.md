# `clippy::expect_used` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.45.0.

Message: using `.expect()` on `Result` or `Option`, which might be better handled

## What it does

Checks for `.expect()` or `.expect_err()` calls on `Result`s and `.expect()` call on `Option`s.

## Why restrict this?

Usually it is better to handle the `None` or `Err` case.
Still, for a lot of quick-and-dirty code, `expect` is a good choice, which is why
this lint is `Allow` by default.

`result.expect()` will let the thread panic on `Err`
values. Normally, you want to implement more sophisticated error handling,
and propagate errors upwards with `?` operator.

## Examples

```rust,ignore
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option.expect("one");
result.expect("one");
```

Use instead:

```rust,ignore
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option?;

// or

result?;
```

## Past names

- `clippy::option_expect_used`
- `clippy::result_expect_used`

## Configuration

- [`allow-expect-in-consts`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/unwrap-and-expect.md#allow-expect-in-consts): Whether `expect` should be allowed in code always evaluated at compile time (default: `true`)
- [`allow-expect-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/unwrap-and-expect.md#allow-expect-in-tests): Whether `expect` should be allowed in test functions or `#[cfg(test)]` (default: `false`)
- [`allow-unwrap-types`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/unwrap-and-expect.md#allow-unwrap-types): List of types to allow `unwrap()` and `expect()` on. (default: `[]`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L669).
