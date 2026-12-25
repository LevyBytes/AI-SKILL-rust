# `clippy::crate_in_macro_def` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.62.0.

Message: using `crate` in a macro definition

## What it does

Checks for usage of `crate` as opposed to `$crate` in a macro definition.

## Why is this bad?

`crate` refers to the macro call's crate, whereas `$crate` refers to the macro definition's
crate. Rarely is the former intended. See:
https://doc.rust-lang.org/reference/macros-by-example.html#hygiene

## Example

```rust,no_run
#[macro_export]
macro_rules! print_message {
    () => {
        println!("{}", crate::MESSAGE);
    };
}
pub const MESSAGE: &str = "Hello!";
```

Use instead:

```rust,no_run
#[macro_export]
macro_rules! print_message {
    () => {
        println!("{}", $crate::MESSAGE);
    };
}
pub const MESSAGE: &str = "Hello!";
```

Note that if the use of `crate` is intentional, an `allow` attribute can be applied to the
macro definition, e.g.:

```rust,ignore
#[allow(clippy::crate_in_macro_def)]
macro_rules! ok { ... crate::foo ... }
```

Source: [`crate_in_macro_def.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/crate_in_macro_def.rs#L10).
