# Call for testing, polishing and stabilization

## Call for testing

Once the implementation is complete,
the feature will be available to nightly users but not yet part of stable Rust.
This is a good time to write a blog post on [the main Rust blog](https://github.com/rust-lang/blog.rust-lang.org/)
and issue a "call for testing".

Some earlier such blog posts include:

1. [The push for GATs stabilization](https://blog.rust-lang.org/2021/08/03/GATs-stabilization-push/)
2. [Changes to `impl Trait` in Rust 2024](https://blog.rust-lang.org/2024/09/05/impl-trait-capture-rules.html)
3. [Async Closures MVP: Call for Testing!](https://blog.rust-lang.org/inside-rust/2024/08/09/async-closures-call-for-testing/)

Alternatively, [*This Week in Rust*](https://github.com/rust-lang/this-week-in-rust) has a [section](https://this-week-in-rust.org/blog/2025/01/22/this-week-in-rust-583/#calls-for-testing) for this.
One example of this having been used is:

- [Call for testing on boolean literals as cfg predicates](https://github.com/rust-lang/rust/issues/131204#issuecomment-2569314526)

Which option to choose might depend on how significant the language change is,
though note that the [*This Week in Rust*](https://github.com/rust-lang/this-week-in-rust) section might be less visible
than a dedicated post on the main Rust blog.

## Polishing

Giving users a polished experience means more than just implementing the feature in rustc.
We need to think about all of the tools and resources that we ship.
This work includes:

- Documenting the language feature in the [Rust Reference](https://github.com/rust-lang/reference).
- Extending [`rustfmt`](https://github.com/rust-lang/rustfmt) to format any new syntax (if applicable).
- Extending [`rust-analyzer`](https://github.com/rust-lang/rust-analyzer) (if applicable).
  The extent of this work can depend on the nature of the language feature,
  as some features don't need to be blocked on *full* support.
   - When a language feature degrades the user experience
     simply by existing before support is implemented in [`rust-analyzer`](https://github.com/rust-lang/rust-analyzer),
     that may lead the lang team to raise a blocking concern.
   - Examples of such might include new syntax that [`rust-analyzer`](https://github.com/rust-lang/rust-analyzer) can't parse
     or type inference changes it doesn't understand when those lead to bogus diagnostics.

## Stabilization

The final step in the feature lifecycle is [stabilization](../stabilizing-language-features/before-the-stabilization-pr.md),
which is when the feature becomes available to all Rust users.
At this point,
backward incompatible changes are generally no longer permitted
(see the lang team's [defined semver policies](https://rust-lang.github.io/rfcs/1122-language-semver.html) for details).
To learn more about stabilization, see the [stabilization guide](../stabilizing-language-features/before-the-stabilization-pr.md).

Source: [`implementing-new-features`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/implementing-new-features.md#call-for-testing).
