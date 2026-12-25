# `clippy::unwrap_used` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.45.0.

Message: using `.unwrap()` on `Result` or `Option`, which should at least get a better message using `expect()`

## What it does

Checks for `.unwrap()` or `.unwrap_err()` calls on `Result`s and `.unwrap()` call on `Option`s.

## Why restrict this?

It is better to handle the `None` or `Err` case,
or at least call `.expect(_)` with a more helpful message. Still, for a lot of
quick-and-dirty code, `unwrap` is a good choice, which is why this lint is
`Allow` by default.

`result.unwrap()` will let the thread panic on `Err` values.
Normally, you want to implement more sophisticated error handling,
and propagate errors upwards with `?` operator.

Even if you want to panic on errors, not all `Error`s implement good
messages on display. Therefore, it may be beneficial to look at the places
where they may get displayed. Activate this lint to do just that.

## Examples

```rust,no_run
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option.unwrap();
result.unwrap();
```

Use instead:

```rust,no_run
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option.expect("more helpful message");
result.expect("more helpful message");
```

If [expect_used](expect-used-lint.md) is enabled, instead:

```rust,ignore
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option?;

// or

result?;
```

## Past names

- `clippy::option_unwrap_used`
- `clippy::result_unwrap_used`

## Configuration

- [`allow-unwrap-in-consts`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/unwrap-and-expect.md#allow-unwrap-in-consts): Whether `unwrap` should be allowed in code always evaluated at compile time (default: `true`)
- [`allow-unwrap-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/unwrap-and-expect.md#allow-unwrap-in-tests): Whether `unwrap` should be allowed in test functions or `#[cfg(test)]` (default: `false`)
- [`allow-unwrap-types`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/unwrap-and-expect.md#allow-unwrap-types): List of types to allow `unwrap()` and `expect()` on. (default: `[]`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4751).
