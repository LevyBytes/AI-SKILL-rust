# `must_use`: why the attribute on the type or a function does not help

- We wouldn't want `#[must_use]` on the `struct Error` because that would
  make the following unproblematic code trigger a warning:

  ```rust
  # struct Error;
  #
  fn f(arg: &str) -> Result<(), Error>
  # { Ok(()) }

  #[test]
  fn t() {
      // Assert that `f` returns error if passed an empty string.
      // A value of type `Error` is unused here but that's not a problem.
      f("").unwrap_err();
  }
  ```

- Using `#[must_use]` on `fn make_error` can't help because the return value
  *is* used, as the right-hand side of a `let` statement. The `let`
  statement looks useless but is in fact necessary for ensuring that
  temporaries within the `format_args` expansion are not kept alive past the
  creation of the `Error`, as keeping them alive past that point can cause
  autotrait issues in async code:

  ```rust
  # #![feature(hint_must_use)]
  #
  # struct Error;
  #
  # macro_rules! make_error {
  #     ($($args:expr),*) => {
  #         core::hint::must_use({
  #             // If `let` isn't used, then `f()` produces a non-Send future.
  #             let error = make_error(core::format_args!($($args),*));
  #             error
  #         })
  #     };
  # }
  #
  # fn make_error(args: core::fmt::Arguments<'_>) -> Error {
  #     Error
  # }
  #
  async fn f() {
      // Using `let` inside the make_error expansion causes temporaries like
      // `unsync()` to drop at the semicolon of that `let` statement, which
      // is prior to the await point. They would otherwise stay around until
      // the semicolon on *this* statement, which is after the await point,
      // and the enclosing Future would not implement Send.
      log(make_error!("look: {:p}", unsync())).await;
  }

  async fn log(error: Error) {/* ... */}

  // Returns something without a Sync impl.
  fn unsync() -> *const () {
      0 as *const ()
  }
  #
  # fn test() {
  #     fn assert_send(_: impl Send) {}
  #     assert_send(f());
  # }
  ```

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L613).
