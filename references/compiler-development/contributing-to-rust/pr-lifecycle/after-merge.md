# After merge: backports and reverting a PR

## Backports

As for further actions, please keep a sharp look-out for a PR whose title begins with
`[beta]` or `[stable]` and which backports the PR in question.
When that one gets merged, the relevant issue can be closed.
The closing comment should mention all PRs that were involved.
If you don't have the permissions to close the issue, please
leave a comment on the original PR asking the reviewer to close it for you.

## Reverting a PR

See ["Reverts"](https://forge.rust-lang.org/compiler/reviews.html#reverts) on Forge.

If a PR is large enough that it's hard to revert, it's ok to simply disable the trigger for the
problematic code, as shown in [#128271](https://github.com/rust-lang/rust/pull/128271).
For MIR optimizations, we can also use the `-Zunsound-mir-opt` option to gate the mir-opt, as shown
in [#132356](https://github.com/rust-lang/rust/pull/132356).

Source: [`pr-lifecycle`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/pr-lifecycle.md#after-merge).
