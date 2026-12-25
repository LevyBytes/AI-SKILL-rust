# `method_call_on_diverging_infer_var` lint (warn by default)

The `method_call_on_diverging_infer_var` lint detects situations in which a method is called on a value resulting from a never-to-any coercion,
without necessary information to infer a type for it.

## Example

```rust,no_run
fn main() {
    let x = panic!();
    x.clone();
}
```

This will produce:

```text
warning: method call on a diverging inference variable
 --> lint_example.rs:3:7
  |
3 |     x.clone();
  |       ^^^^^
  |
  = help: consider providing a type annotation
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #156047 <https://github.com/rust-lang/rust/issues/156047>
  = note: `#[warn(method_call_on_diverging_infer_var)]` (part of `#[warn(future_incompatible)]`) on by default
```

## Explanation

Rust does not generally allow calling methods on values which do not have a known type,
such a result of a never-to-any coercion with no type specified.

To aid with transition of code calling methods on `Infallible` after changing `Infallible` to be an alias for `!`, rustc *temporarily* allows such calls.
This will (once again) become an error in the future.

Thanks to never-to-any coercion you can replace method calls on `!` with the use of the `!` variable, or an `as` cast to an explicit type:

```diff
- x.clone()
+ x
```

```diff
- result.map(|x| x.convert_error())?;
+ result.map(|x| x as ErrorType)?;
```

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#method-call-on-diverging-infer-var).
