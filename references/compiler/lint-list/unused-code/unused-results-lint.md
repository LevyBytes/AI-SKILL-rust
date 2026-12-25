# `unused_results` lint (allowed by default)

The `unused_results` lint checks for the unused result of an
expression in a statement.

## Example

```rust,compile_fail
#![deny(unused_results)]
fn foo<T>() -> T { panic!() }

fn main() {
    foo::<usize>();
}
```

This will produce:

```text
error: unused result of type `usize`
 --> lint_example.rs:5:5
  |
5 |     foo::<usize>();
  |     ^^^^^^^^^^^^^^^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unused_results)]
  |         ^^^^^^^^^^^^^^
```

## Explanation

Ignoring the return value of a function may indicate a mistake. In
cases were it is almost certain that the result should be used, it is
recommended to annotate the function with the [`must_use` attribute](../../../language/attributes/diagnostics/must-use-syntax-messages-and-types.md).
Failure to use such a return value will trigger the [`unused_must_use`
lint](unused-must-use-lint.md) which is warn-by-default. The `unused_results` lint is
essentially the same, but triggers for *all* return values.

This lint is "allow" by default because it can be noisy, and may not be
an actual problem. For example, calling the `remove` method of a `Vec`
or `HashMap` returns the previous value, which you may not care about.
Using this lint would require explicitly ignoring or discarding such
values.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unused-results).
