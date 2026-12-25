# `std::eprint!` and `std::eprintln!`

## `eprint!`

```rust
macro_rules! eprint {
    ($($arg:tt)*) => { ... };
}
```

`std::eprint`. Stable since 1.19.0.

Prints to the standard error.

Equivalent to the [`print!`](print-macro.md) macro, except that output goes to
[`io::stderr`](../io/stderr-function.md) instead of [`io::stdout`](../io/stdout-function.md). See [`print!`](print-macro.md) for
example usage.

Use `eprint!` only for error and progress messages. Use `print!`
instead for the primary output of your program.

See the formatting documentation in [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md)
for details of the macro argument syntax.

### Panics

Panics if writing to `io::stderr` fails.

Writing to non-blocking stderr can cause an error, which will lead
this macro to panic.

### Examples

```rust
eprint!("Error: Could not complete task");
```

## `eprintln!`

```rust
macro_rules! eprintln {
    () => { ... };
    ($($arg:tt)*) => { ... };
}
```

`std::eprintln`. Stable since 1.19.0.

Prints to the standard error, with a newline.

Equivalent to the [`println!`](println-macro.md) macro, except that output goes to
[`io::stderr`](../io/stderr-function.md) instead of [`io::stdout`](../io/stdout-function.md). See [`println!`](println-macro.md) for
example usage.

Use `eprintln!` only for error and progress messages. Use `println!`
instead for the primary output of your program.

See the formatting documentation in [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md)
for details of the macro argument syntax.

### Panics

Panics if writing to `io::stderr` fails.

Writing to non-blocking stderr can cause an error, which will lead
this macro to panic.

### Examples

```rust
eprintln!("Error: Could not complete task");
```

Source: [`macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/macros.rs#L183).
