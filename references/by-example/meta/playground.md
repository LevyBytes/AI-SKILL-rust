# Playground for documentation examples

The [Rust Playground](https://play.rust-lang.org/) is a way to experiment with
Rust code through a web interface.

## Using it with `mdbook`

In [`mdbook`](https://github.com/rust-lang/mdBook), you can make code examples playable and editable.

```rust,editable
fn main() {
    println!("Hello World!");
}
```

This allows the reader to both run your code sample, but also modify and tweak
it. The key here is the adding of the word `editable` to your codefence block
separated by a comma.

````markdown
```rust,editable
//...place your code here
```
````

Additionally, you can add `ignore` if you want `mdbook` to skip your code when
it builds and tests.

````markdown
```rust,editable,ignore
//...place your code here
```
````

## Using it with docs

You may have noticed in some of the [official Rust docs](../../core/core-crate.md) a
button that says "Run", which opens the code sample up in a new tab in Rust
Playground. This feature is enabled if you use the `#[doc]` attribute called
[`html_playground_url`](../../rustdoc/how-to-write-documentation/the-doc-attribute/crate-level-options.md#html_playground_url).

```text
#![doc(html_playground_url = "https://play.rust-lang.org/")]
//! ```
//! println!("Hello World");
//! ```
```

### See also:

- [The Rust Playground](https://play.rust-lang.org/)
- [The Rust Playground On Github](https://github.com/integer32llc/rust-playground/)
- [The rustdoc Book](../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)

Source: [`playground`](https://doc.rust-lang.org/1.100.1/rust-by-example/meta/playground.html).
