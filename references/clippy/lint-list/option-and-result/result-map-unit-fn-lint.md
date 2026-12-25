# `clippy::result_map_unit_fn` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using `result.map(f)`, where `f` is a function or closure that returns `()`

## What it does

Checks for usage of `result.map(f)` where f is a function
or closure that returns the unit type `()`.

## Why is this bad?

Readability, this can be written more clearly with
an if let statement

## Example

```rust,no_run
# fn do_stuff() -> Result<String, String> { Ok(String::new()) }
# fn log_err_msg(foo: String) -> Result<String, String> { Ok(foo) }
# fn format_msg(foo: String) -> String { String::new() }
let x: Result<String, String> = do_stuff();
x.map(log_err_msg);
# let x: Result<String, String> = do_stuff();
x.map(|msg| log_err_msg(format_msg(msg)));
```

The correct use would be:

```rust,no_run
# fn do_stuff() -> Result<String, String> { Ok(String::new()) }
# fn log_err_msg(foo: String) -> Result<String, String> { Ok(foo) }
# fn format_msg(foo: String) -> String { String::new() }
let x: Result<String, String> = do_stuff();
if let Ok(msg) = x {
    log_err_msg(msg);
};
# let x: Result<String, String> = do_stuff();
if let Ok(msg) = x {
    log_err_msg(format_msg(msg));
};
```

Source: [`map_unit_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/map_unit_fn.rs#L53).
