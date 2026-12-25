# Comment explaining what the test is about

The first comment of a test file should **summarize the point of the test**, and
highlight what is important about it.
If there is an issue number associated with the test, include the issue number.

This comment doesn't have to be super extensive.
Just something like the following might be enough:
"Regression test for #18060: match arms were matching in the wrong order".

These comments are very useful to others later on when your test breaks, since
they often can highlight what the problem is.
They are also useful if for some
reason the tests need to be refactored, since they let others know which parts
of the test were important.
Often a test must be rewritten because it no longer
tests what it was meant to test, and then it's useful to know what it *was*
meant to test exactly.

Source: [`adding`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/adding.md#comment-explaining-what-the-test-is-about).
