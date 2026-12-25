# Error codes and explanations: when an error needs one

Most errors have an associated error code.
Error codes are linked to long-form
explanations which contains an example of how to trigger the error and in-depth
details about the error.
They may be viewed with the `--explain` flag, or via the [error index](https://doc.rust-lang.org/error-index.html).

As a general rule, give an error a code (with an associated explanation) if the
explanation would give more information than the error itself.
A lot of the time it's better to put all the information in the emitted error itself.
However,
sometimes that would make the error verbose or there are too many possible
triggers to include useful information for all cases in the error, in which case
it's a good idea to add an explanation.[^estebank]
As always, if you are not sure, just ask your reviewer!

If you decide to add a new error with an associated error code, please read
[this section](allocating-error-codes.md) for a guide and important details about the process.

[^estebank]: This rule of thumb was suggested by **@estebank** [here](https://github.com/rust-lang/rustc-dev-guide/pull/967#issuecomment-733218283).

Source: [`diagnostics`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics.md#error-codes-and-explanations).
