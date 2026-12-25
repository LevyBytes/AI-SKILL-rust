# Finding help and experts for a part of the compiler

See also ["Asking
Questions"](https://forge.rust-lang.org/how-to-start-contributing.html#asking-questions).

## Experts

Not all `t-compiler` members are experts on all parts of `rustc`;
it's a pretty large project.
To find out who could have some expertise on
different parts of the compiler, [consult triagebot assign groups](https://github.com/rust-lang/rust/blob/HEAD/triagebot.toml).
The sections that start with `[assign*` in `triagebot.toml` file.
But also, feel free to ask questions even if you can't figure out who to ping.

Another way to find experts for a given part of the compiler is to see who has made recent commits.
For example, to find people who have recently worked on name resolution since the 1.68.2 release,
you could run `git shortlog -n 1.68.2.. compiler/rustc_resolve/`.
Ignore any commits starting with
"Rollup merge" or commits by `@bors` (see [CI contribution procedures](../contributing-to-rust/bug-reports-and-other-procedures.md) for
more information about these commits).

Source: [`getting-started`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/getting-started.md#finding-help).
