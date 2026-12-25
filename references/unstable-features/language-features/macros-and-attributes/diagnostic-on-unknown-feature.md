# `diagnostic_on_unknown` language feature: where `#[diagnostic::on_unknown]` may stand

The tracking issue for this feature is: [#152900](https://github.com/rust-lang/rust/issues/152900)

The `diagnostic_on_unknown` feature allows use of the `#[diagnostic::on_unknown]` attribute. It should be
placed on use and module declarations as well as the crate root, though it is not an error to be located in other
positions. This attribute is a hint to the compiler to supplement the error message when the
annotated declaration is involved in a name resolution error.

Format parameters with the given named parameter will be replaced with the following text:

-  `{Unresolved}` - The `SimplePathSegment` of the import path that could not be resolved.
-  `{This}` - The name of the annotated item. On `use` statements this is identical to `{Unresolved}`.

The original error message will not be suppressed but is emitted as a note instead.

## On use declarations

```rust,edition2018,compile_fail,E0432
#![feature(diagnostic_on_unknown)]

#[diagnostic::on_unknown(
    message = "`{Unresolved}` doesn't exist",
    label = "you did something silly here"
)]
use doesnt_exist;
```

This will result in the following error:

```text
error[E0432]: `doesnt_exist` doesn't exist
 --> src/lib.rs:7:5
  |
7 | use doesnt_exist;
  |     ^^^^^^^^^^^^ you did something silly here
  |
  = note: unresolved import `doesnt_exist`

For more information about this error, try `rustc --explain E0432`.
```

## On module declarations

```rust,edition2018,compile_fail,E0432
#![feature(diagnostic_on_unknown)]

#[diagnostic::on_unknown(
    message = "module `{This}` is empty, there is no `{Unresolved}` here",
    label = "can't import something from an empty module"
)]
mod empty {}

use empty::what;
```

This will result in the following error:

```text
error[E0432]: module `empty` is empty, there is no `what` here
 --> src/lib.rs:9:5
  |
9 | use empty::what;
  |     ^^^^^^^----
  |            |
  |            can't import something from an empty module
  |
  = note: unresolved import `empty::what`
```

## On the crate root

This additionally requires the `#![feature(custom_inner_attributes)]` feature:

```rust,edition2018,compile_fail,E0432
#![feature(diagnostic_on_unknown)]
#![feature(custom_inner_attributes)]
#![diagnostic::on_unknown(message = "Say `{Unresolved}` again!")]

use self::what;
```

Source: [`diagnostic-on-unknown`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/diagnostic-on-unknown.html).
