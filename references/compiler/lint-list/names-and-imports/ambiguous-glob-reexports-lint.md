# `ambiguous_glob_reexports` lint (warn by default)

The `ambiguous_glob_reexports` lint detects cases where names re-exported via globs
collide. Downstream users trying to use the same name re-exported from multiple globs
will receive a warning pointing out redefinition of the same name.

## Example

```rust,compile_fail
#![deny(ambiguous_glob_reexports)]
pub mod foo {
    pub type X = u8;
}

pub mod bar {
    pub type Y = u8;
    pub type X = u8;
}

pub use foo::*;
pub use bar::*;


pub fn main() {}
```

This will produce:

```text
error: ambiguous glob re-exports
  --> lint_example.rs:11:9
   |
11 | pub use foo::*;
   |         ^^^^^^ the name `X` in the type namespace is first re-exported here
12 | pub use bar::*;
   |         ------ but the name `X` in the type namespace is also re-exported here
   |
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(ambiguous_glob_reexports)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

This was previously accepted but it could silently break a crate's downstream users code.
For example, if `foo::*` and `bar::*` were re-exported before `bar::X` was added to the
re-exports, down stream users could use `this_crate::X` without problems. However, adding
`bar::X` would cause compilation errors in downstream crates because `X` is defined
multiple times in the same namespace of `this_crate`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ambiguous-glob-reexports).
