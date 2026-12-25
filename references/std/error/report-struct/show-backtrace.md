# `Report`: `show_backtrace`

```rust
pub fn show_backtrace(self, show_backtrace: bool) -> Self
```

`impl<E> Report<E>`. Nightly-only: `error_reporter`.

Display backtrace if available when using pretty output format.

## Examples

**Note**: Report will search for the first `Backtrace` it can find starting from the
outermost error. In this example it will display the backtrace from the second error in the
sources, `SuperErrorSideKick`.

The full example is in [show-backtrace-example.rs](../../../../assets/std/show-backtrace-example.rs), 50 lines.

This example produces something similar to the following output:

```console
Error: SuperError is here!

Caused by:
      SuperErrorSideKick is here!

Stack backtrace:
   0: rust_out::main::_doctest_main_src_error_rs_1158_0::SuperErrorSideKick::new
   1: rust_out::main::_doctest_main_src_error_rs_1158_0
   2: rust_out::main
   3: core::ops::function::FnOnce::call_once
   4: std::sys::backtrace::__rust_begin_short_backtrace
   5: std::rt::lang_start::{{closure}}
   6: std::panicking::try
   7: std::rt::lang_start_internal
   8: std::rt::lang_start
   9: main
  10: __libc_start_main
  11: _start
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/error.rs#L439).
