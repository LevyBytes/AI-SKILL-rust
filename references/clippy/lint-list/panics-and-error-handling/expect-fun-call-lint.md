# `clippy::expect_fun_call` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: using any `expect` method with a function call

## What it does

Checks for calls to `.expect(&format!(...))`, `.expect(foo(..))`,
etc., and suggests to use `unwrap_or_else` instead

## Why is this bad?

The function will always be called.

## Known problems

If the function has side-effects, not calling it will
change the semantics of the program, but you shouldn't rely on that anyway.

## Example

```rust,no_run
# let foo = Some(String::new());
# let err_code = "418";
# let err_msg = "I'm a teapot";
foo.expect(&format!("Err {}: {}", err_code, err_msg));

// or

# let foo = Some(String::new());
foo.expect(format!("Err {}: {}", err_code, err_msg).as_str());
```

Use instead:

```rust,no_run
# let foo = Some(String::new());
# let err_code = "418";
# let err_msg = "I'm a teapot";
foo.unwrap_or_else(|| panic!("Err {}: {}", err_code, err_msg));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L631).
