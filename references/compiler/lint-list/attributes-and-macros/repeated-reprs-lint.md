# `repeated_reprs` lint (warn by default)

The `repeated_reprs` lint detects when the same representation is
specified more than once in a `#[repr(..)]` attribute.

## Example

```rust
#[repr(C)]
#[repr(C)]
enum Foo { A }
```

This will produce:

```text
warning: `#[repr(..)]` attribute is specified more than once
 --> lint_example.rs:2:8
  |
2 | #[repr(C)]
  |        ^
3 | #[repr(C)]
  |        ^
  |
  = note: for consistency, only specify the representation once
  = note: `#[warn(repeated_reprs)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

While some representations may be specified more than once, the compiler
will reject repeated uses of some others. For consistency, prefer to
only specify the representation once.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#repeated-reprs).
