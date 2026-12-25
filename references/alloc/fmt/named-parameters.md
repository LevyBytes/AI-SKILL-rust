# `std::fmt`: named parameters and captured variables

## Named parameters

Rust itself does not have a Python-like equivalent of named parameters to a
function, but the [`format!`](../format-macro.md) macro is a syntax extension that allows it to
leverage named parameters. Named parameters are listed at the end of the
argument list and have the syntax:

```text
identifier '=' expression
```

For example, the following [`format!`](../format-macro.md) expressions all use named arguments:

```rust
# #![allow(unused_must_use)]
format!("{argument}", argument = "test");   // => "test"
format!("{name} {}", 1, name = 2);          // => "2 1"
format!("{a} {c} {b}", a="a", b='b', c=3);  // => "a 3 b"
```

If a named parameter does not appear in the argument list, `format!` will
reference a variable with that name in the current scope.

```rust
# #![allow(unused_must_use)]
let argument = 2 + 2;
format!("{argument}");   // => "4"

fn make_string(a: u32, b: &str) -> String {
    format!("{b} {a}")
}
make_string(927, "label"); // => "label 927"
```

It is not valid to put positional parameters (those without names) after
arguments that have names. Like with positional parameters, it is not
valid to provide named parameters that are unused by the format string.

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
