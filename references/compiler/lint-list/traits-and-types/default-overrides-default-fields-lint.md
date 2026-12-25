# `default_overrides_default_fields` lint (deny by default)

The `default_overrides_default_fields` lint checks for manual `impl` blocks of the
`Default` trait of types with default field values.

## Example

```rust,compile_fail
#![feature(default_field_values)]
struct Foo {
    x: i32 = 101,
    y: NonDefault,
}

struct NonDefault;

#[deny(default_overrides_default_fields)]
impl Default for Foo {
    fn default() -> Foo {
        Foo { x: 100, y: NonDefault }
    }
}
```

This will produce:

```text
error: `Default` impl doesn't use the declared default field values
  --> lint_example.rs:11:1
   |
11 | / impl Default for Foo {
12 | |     fn default() -> Foo {
13 | |         Foo { x: 100, y: NonDefault }
   | |                  --- this field has a default value
14 | |     }
15 | | }
   | |_^
   |
   = help: use the default values in the `impl` with `Struct { mandatory_field, .. }` to avoid them diverging over time
note: the lint level is defined here
  --> lint_example.rs:10:8
   |
10 | #[deny(default_overrides_default_fields)]
   |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Manually writing a `Default` implementation for a type that has
default field values runs the risk of diverging behavior between
`Type { .. }` and `<Type as Default>::default()`, which would be a
foot-gun for users of that type that would expect these to be
equivalent. If `Default` can't be derived due to some fields not
having a `Default` implementation, we encourage the use of `..` for
the fields that do have a default field value.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#default-overrides-default-fields).
