# `env!` and `option_env!` macros

## `env!`

```rust
macro_rules! env {
    ($name:expr $(,)?) => { ... };
    ($name:expr, $error_msg:expr $(,)?) => { ... };
}
```

`std::env`, also `core::env`. Stable since 1.0.0.

Inspects an environment variable at compile time.

This macro will expand to the value of the named environment variable at
compile time, yielding an expression of type `&'static str`. Use
[`std::env::var`](../../std/env/var-and-var-os.md) instead if you want to read the value at runtime.

If the environment variable is not defined, then a compilation error
will be emitted. To not emit a compile error, use the [`option_env!`](#option_env)
macro instead. A compilation error will also be emitted if the
environment variable is not a valid Unicode string.

### Examples

```rust
let path: &'static str = env!("PATH");
println!("the $PATH variable at the time of compiling was: {path}");
```

You can customize the error message by passing a string as the second
parameter:

```rust,compile_fail
let doc: &'static str = env!("documentation", "what's that?!");
```

If the `documentation` environment variable is not defined, you'll get
the following error:

```text
error: what's that?!
```

## `option_env!`

```rust
macro_rules! option_env {
    ($name:expr $(,)?) => { ... };
}
```

`std::option_env`, also `core::option_env`. Stable since 1.0.0.

Optionally inspects an environment variable at compile time.

If the named environment variable is present at compile time, this will
expand into an expression of type `Option<&'static str>` whose value is
`Some` of the value of the environment variable (a compilation error
will be emitted if the environment variable is not a valid Unicode
string). If the environment variable is not present, then this will
expand to `None`. See [`Option<T>`](../option/option-enum/option-enum.md) for more information on this
type.  Use [`std::env::var`](../../std/env/var-and-var-os.md) instead if you want to read the value at
runtime.

A compile time error is only emitted when using this macro if the
environment variable exists and is not a valid Unicode string. To also
emit a compile error if the environment variable is not present, use the
[`env!`](#env) macro instead.

### Examples

```rust
let key: Option<&'static str> = option_env!("SECRET_KEY");
println!("the secret key might be: {key:?}");
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1076).
