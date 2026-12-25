# Walkthrough: a new language feature, from design to stabilization: overview

## Walkthrough: a new language feature, from design to stabilization

This chapter walks through the design and implementation of a new language feature.
Some of these steps are specific to language features, but many also extend to library features.

## Overview

The feature I will discuss in this chapter is the `?` Kleene operator for macros.
Basically, we want to be able to write something like this:

```rust,ignore
macro_rules! foo {
    ($arg:ident $(, $optional_arg:ident)?) => {
        println!("{}", $arg);

        $(
            println!("{}", $optional_arg);
        )?
    }
}

fn main() {
    let x = 0;
    foo!(x); // ok! prints "0"
    foo!(x, x); // ok! prints "0 0"
}
```

So basically, the `$(pat)?` matcher in the macro means "this pattern can occur
0 or 1 times", similar to other regex syntaxes.

There were a number of steps to go from an idea to stable Rust feature.
Here is a quick list.
We will go through each of these in order below.
As I mentioned before, not all of these are needed for every type of contribution.

- **Idea discussion/Pre-RFC**  A Pre-RFC is an early draft or design discussion of a feature.
  This stage is intended to flesh out the design space a bit and
  get a grasp on the different merits and problems with an idea.
  It's a great way to get early feedback on your idea before presenting it to the wider audience.
  You can find the original discussion [here](https://internals.rust-lang.org/t/pre-rfc-at-most-one-repetition-macro-patterns/6557).
- **RFC**  This is when you formally present your idea to the community for consideration.
  You can find the RFC [here](https://github.com/rust-lang/rfcs/pull/2298).
- **Implementation** Implement your idea unstably in the compiler.
  You can find the original implementation [here](https://github.com/rust-lang/rust/pull/47752).
- **Possibly iterate/refine** As the community gets experience with your
  feature on the nightly compiler and in `std`, there may be additional
  feedback about design choice that might be adjusted.
  This particular feature went [through](https://github.com/rust-lang/rust/pull/49719) a [number](https://github.com/rust-lang/rust/pull/51336) of [iterations](https://github.com/rust-lang/rust/pull/51587).
- **Stabilization** When your feature has baked enough, a Rust team member may
  [propose to stabilize it](https://github.com/rust-lang/rust/issues/48075#issuecomment-433177613).
  If there is consensus, this is done.
- **Relax** Your feature is now a stable Rust feature!

Source: [`lang-feature`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/walkthroughs/lang-feature.md).
