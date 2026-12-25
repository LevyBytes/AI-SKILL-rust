# Type errors: `TyKind::Error` and `ErrorGuaranteed`

There is a `TyKind::Error` that is produced when the user makes a type error.
The idea is that
we would propagate this type and suppress other errors that come up due to it so as not to overwhelm
the user with cascading compiler error messages.

There is an **important invariant** for `TyKind::Error`.
The compiler should **never** produce `Error` unless we **know** that an error has already been
reported to the user.
This is usually
because (a) you just reported it right there or (b) you are propagating an existing Error type (in
which case the error should've been reported when that error type was produced).

It's important to maintain this invariant because the whole point of the `Error` type is to suppress
other errors -- i.e., we don't report them. If we were to produce an `Error` type without actually
emitting an error to the user, then this could cause later errors to be suppressed, and the
compilation might inadvertently succeed!

Sometimes there is a third case.
You believe that an error has been reported, but you believe it
would've been reported earlier in the compilation, not locally.
In that case, you can create a "delayed bug" with [`delayed_bug`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_errors/struct.DiagCtxt.html#method.delayed_bug) or [`span_delayed_bug`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_errors/struct.DiagCtxt.html#method.span_delayed_bug).
This will make a note that you expect
compilation to yield an error -- if, however, compilation should succeed, then it will trigger a
compiler bug report.

For added safety, it's not actually possible to produce a `TyKind::Error` value
outside of [`rustc_middle::ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/index.html); there is a private member of
`TyKind::Error` that prevents it from being constructable elsewhere.
Instead,
one should use the [`Ty::new_error`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html#method.new_error) or [`Ty::new_error_with_message`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html#method.new_error_with_message) methods.
These methods either take an `ErrorGuaranteed`
or call `span_delayed_bug` before returning an interned `Ty` of kind `Error`.
If you were already planning to use [`span_delayed_bug`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_errors/struct.DiagCtxt.html#method.span_delayed_bug), then you can just pass the
span and message to [`ty_error_with_message`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html#method.new_error_with_message) instead to avoid a redundant delayed bug.

Source: [`ty`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/ty.md#type-errors).
