# High-level compiler architecture: how the following parts are organized

The remaining parts of this guide discuss how the compiler works. They go
through everything from high-level structure of the compiler to how each stage
of compilation works. They should be friendly to both readers interested in the
end-to-end process of compilation _and_ readers interested in learning about a
specific system they wish to contribute to. If anything is unclear, feel free
to file an issue on the [rustc-dev-guide
repo](https://github.com/rust-lang/rustc-dev-guide/issues) or contact the compiler
team, as detailed in [this chapter from Part 1](../contributing-to-rust/about-the-compiler-team/team-discussion-and-reviewers.md).

In this part, we will look at the high-level architecture of the compiler. In
particular, we will look at three overarching design choices that impact the
whole compiler: the query system, incremental compilation, and interning.

Source: [`part-2-intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/part-2-intro.md).
