# The `ignore` attribute

r[attributes.testing.ignore]

r[attributes.testing.ignore.intro]
The *`ignore` [attribute](../attributes.md)* can be used with the [`test` attribute](the-test-attribute.md) to tell the test harness to not execute that function as a test.

> [!EXAMPLE]
> ```rust,no_run
> #[test]
> #[ignore]
> fn check_thing() {
>     // …
> }
> ```

> [!NOTE]
> The `rustc` test harness supports the `--include-ignored` flag to force ignored tests to be run.

r[attributes.testing.ignore.syntax]
The `ignore` attribute uses the [MetaWord](../meta-item-attribute-syntax.md) and [MetaNameValueStr](../meta-item-attribute-syntax.md) syntaxes.

r[attributes.testing.ignore.reason]
The [MetaNameValueStr](../meta-item-attribute-syntax.md) form of the `ignore` attribute provides a way to specify a reason why the test is ignored.

> [!EXAMPLE]
> ```rust,no_run
> #[test]
> #[ignore = "not yet implemented"]
> fn mytest() {
>     // …
> }
> ```

r[attributes.testing.ignore.allowed-positions]
The `ignore` attribute may only be applied to functions annotated with the `test` attribute.

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[attributes.testing.ignore.duplicates]
Only the first use of `ignore` on a function has effect.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

r[attributes.testing.ignore.behavior]
Ignored tests are still compiled when in test mode, but they are not executed.

Source: [`testing`](https://doc.rust-lang.org/1.100.1/reference/attributes/testing.html#the-ignore-attribute).
