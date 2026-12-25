# `trivial_bounds` lint (warn by default)

The `trivial_bounds` lint detects trait bounds that don't depend on
any type parameters.

## Example

```rust
#![feature(trivial_bounds)]
pub struct A where i32: Copy;
```

This will produce:

```text
warning: trait bound i32: Copy does not depend on any type or lifetime parameters
 --> lint_example.rs:3:25
  |
3 | pub struct A where i32: Copy;
  |                         ^^^^
  |
  = note: `#[warn(trivial_bounds)]` on by default
```

## Explanation

Usually you would not write a trait bound that you know is always
true, or never true. However, when using macros, the macro may not
know whether or not the constraint would hold or not at the time when
generating the code. Currently, the compiler does not alert you if the
constraint is always true, and generates an error if it is never true.
The `trivial_bounds` feature changes this to be a warning in both
cases, giving macros more freedom and flexibility to generate code,
while still providing a signal when writing non-macro code that
something is amiss.

See [RFC 2056](https://rust-lang.github.io/rfcs/2056-allow-trivial-where-clause-constraints.html) for more details. This feature is currently only
available on the nightly channel, see [tracking issue #48214](https://github.com/rust-lang/rust/issues/48214).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#trivial-bounds).
