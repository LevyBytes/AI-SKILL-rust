# `invalid_type_param_default` lint (deny by default)

The `invalid_type_param_default` lint detects type parameter defaults
erroneously allowed in an invalid location.

## Example

```rust,compile_fail
fn foo<T=i32>(t: T) {}
```

This will produce:

```text
error: defaults for generic parameters are not allowed here
 --> lint_example.rs:2:8
  |
2 | fn foo<T=i32>(t: T) {}
  |        ^^^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #36887 <https://github.com/rust-lang/rust/issues/36887>
  = note: `#[deny(invalid_type_param_default)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

Default type parameters were only intended to be allowed in certain
situations, but historically the compiler allowed them everywhere.
This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard
error in the future. See [issue #36887](https://github.com/rust-lang/rust/issues/36887) for more details.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#invalid-type-param-default).
