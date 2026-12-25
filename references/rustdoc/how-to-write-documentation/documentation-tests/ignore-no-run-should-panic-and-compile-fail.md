# Code block attributes: `ignore`, `should_panic`, `no_run` and `compile_fail`

## Attributes

Code blocks can be annotated with attributes that tell `rustdoc` how to build and interpret the test.
They follow the [code fence](https://spec.commonmark.org/0.29/#code-fence) in the opening line.
As such, they share the place with language strings like `rust` or `text`.
Multiple attributes can be provided by separating them with commas, spaces or tabs.
You can also write comments which are enclosed in parentheses `(…)`.

As alluded to in the introduction at the very top,
unless you specify `rust` or something that isn't an attribute (except for `custom`),
the code block is assumed to be Rust source code (and is syntax highlighted as such).

You can of course add `rust` explicitly (like `rust,ignore`) if the Markdown is also consumed by
other tools (e.g., if it's contained inside of a `README.md` that's included via `include_str`).

## `ignore`

The `ignore` attribute tells `rustdoc` to ignore your code. This is useful if you would like to
have Rust syntax highlighting but the snippet is incomplete or pseudocode.
It is customary to add the reason why it should be ignored in a `(…)` comment.

```rust
/// ```ignore
/// fn foo() {
/// ```
///
/// ```ignore (needs extra dependency)
/// use dependency::functionality;
/// functionality();
/// ```
# fn foo() {}
```

Do note that this is almost never what you want as it's the most generic.
Instead, consider annotating it with `text` if it's not code or
using `#`s to get a working example that only shows the part you care about.

## `should_panic`

`should_panic` tells `rustdoc` that the code should compile correctly but
panic during execution. If the code doesn't panic, the test will fail.

```rust
/// ```should_panic
/// assert!(false);
/// ```
# fn foo() {}
```

## `no_run`

The `no_run` attribute will compile your code but not run it. This is
important for examples such as "Here's how to retrieve a web page,"
which you would want to ensure compiles, but might be run in a test
environment that has no network access. This attribute can also be
used to demonstrate code snippets that can cause Undefined Behavior.

```rust
/// ```no_run
/// loop {
///     println!("Hello, world");
/// }
/// ```
# fn foo() {}
```

## `compile_fail`

`compile_fail` tells `rustdoc` that the compilation should fail. If it
compiles, then the test will fail.

```rust
/// ```compile_fail
/// let x = 5;
/// x += 2; // shouldn't compile!
/// ```
# fn foo() {}
```

However, please note that code failing with the current Rust release may work in a future release,
as new features are added!

Source: [`documentation-tests`](https://doc.rust-lang.org/1.100.1/rustdoc/write-documentation/documentation-tests.html#attributes).
