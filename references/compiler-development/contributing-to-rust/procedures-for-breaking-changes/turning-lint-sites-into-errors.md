# Removing a lint: update the places that issue it, and the tests

## Update the places that issue the lint

Finally, the last class of references you will see are the places that actually
**trigger** the lint itself (i.e., what causes the warnings to appear). These
you do not want to delete.
Instead, you want to convert them into errors.
In this case, the [`add_lint` call](https://github.com/rust-lang/rust/blob/085d71c3efe453863739c1fb68fd9bd1beff214f/src/librustc_typeck/coherence/inherent.rs#L300-L303) looks like this:

```rust
self.tcx.sess.add_lint(lint::builtin::OVERLAPPING_INHERENT_IMPLS,
                       node_id,
                       self.tcx.span_of_impl(item1).unwrap(),
                       msg);
```

You'll also often find `node_span_lint` used for this.

We want to convert this into an error.
In some cases, there may be an existing error for this scenario.
In others, we will need to allocate a fresh diagnostic code.
 [Instructions for allocating a fresh diagnostic
code can be found here.](../../supporting-infrastructure/errors-and-lints/allocating-error-codes.md) You may want
to mention in the extended description that the compiler behavior
changed on this point, and include a reference to the tracking issue for the change.

Let's say that we've adopted `E0592` as our code.
Then we can change the `add_lint()` call above to something like:

```rust
struct_span_code_err!(self.dcx(), self.tcx.span_of_impl(item1).unwrap(), E0592, msg)
    .emit();
```

Or better: a structured diagnostic like this:

```rust
#[derive(Diagnostic)]
struct MyDiagnostic {
    #[label]
    span: Span,
    ...
}
```

## Update tests

Finally, run the test suite.
These should be some tests that used to reference
the `overlapping_inherent_impls` lint; those will need to be updated.
In general, if the test used to have `#[deny(overlapping_inherent_impls)]`, that
can just be removed.

```
./x test
```

## All done!

Open a PR.

Source: [`bug-fix-procedure`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/bug-fix-procedure.md#update-the-places-that-issue-the-lint).
