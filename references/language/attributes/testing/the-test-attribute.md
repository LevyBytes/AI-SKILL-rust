# Testing attributes: the `test` attribute

## Testing attributes

r[attributes.testing]

r[attributes.testing.intro]
The following [attributes](../attributes.md) are used for specifying functions for performing
tests. Compiling a crate in "test" mode enables building the test functions
along with a test harness for executing the tests. Enabling the test mode also
enables the [`test` conditional compilation option](../../conditional-compilation/test-debug-assertions-proc-macro-and-panic.md#test).

## The `test` attribute

r[attributes.testing.test]

r[attributes.testing.test.intro]
The *`test` [attribute](../attributes.md)* marks a function to be executed as a test.

> [!EXAMPLE]
> ```rust,no_run
> # pub fn add(left: u64, right: u64) -> u64 { left + right }
> #[test]
> fn it_works() {
>     let result = add(2, 2);
>     assert_eq!(result, 4);
> }
> ```

r[attributes.testing.test.syntax]
The `test` attribute uses the [MetaWord](../meta-item-attribute-syntax.md) syntax.

r[attributes.testing.test.allowed-positions]
The `test` attribute may only be applied to [free functions](../../appendices/glossary/names-items-crates-and-modules.md#free-item) that are monomorphic, that take no arguments, and where the return type implements the [`Termination`](../../../std/process/termination-trait.md) trait.

> [!NOTE]
> Some of types that implement the [`Termination`](../../../std/process/termination-trait.md) trait include:
> * `()`
> * `Result<T, E> where T: Termination, E: Debug`

r[attributes.testing.test.duplicates]
Only the first use of `test` on a function has effect.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

r[attributes.testing.test.stdlib]
The `test` attribute is exported from the standard library prelude as [`std::prelude::v1::test`](../../../core/prelude/test-attribute-macros.md).

r[attributes.testing.test.enabled]
These functions are only compiled when in test mode.

> [!NOTE]
> The test mode is enabled by passing the `--test` argument to `rustc` or using `cargo test`.

r[attributes.testing.test.success]
The test harness calls the returned value's [`report`](../../../std/process/termination-trait.md#report) method, and classifies the test as passed or failed depending on whether the resulting [`ExitCode`](../../../std/process/exit-code-struct/exit-code-struct.md) represents successful termination.
In particular:

* Tests that return `()` pass as long as they terminate and do not panic.
* Tests that return a `Result<(), E>` pass as long as they return `Ok(())`.
* Tests that return `ExitCode::SUCCESS` pass, and tests that return `ExitCode::FAILURE` fail.
* Tests that do not terminate neither pass nor fail.

> [!EXAMPLE]
> ```rust,no_run
> # use std::io;
> # fn setup_the_thing() -> io::Result<i32> { Ok(1) }
> # fn do_the_thing(s: &i32) -> io::Result<()> { Ok(()) }
> #[test]
> fn test_the_thing() -> io::Result<()> {
>     let state = setup_the_thing()?; // expected to succeed
>     do_the_thing(&state)?;          // expected to succeed
>     Ok(())
> }
> ```

Source: [`testing`](https://doc.rust-lang.org/1.100.1/reference/attributes/testing.html).
