# `<<< HEAD` in a file: conflict markers

## I see `<<< HEAD`?

You were probably in the middle of a rebase or merge conflict.
See [Conflicts](rebasing-and-conflicts.md) for how to fix the conflict.
If you don't care about the changes
and just want to get a clean copy of the repository back, you can use `git reset`:

```console
# WARNING: this throws out any local changes you've made! Consider resolving the conflicts instead.
git reset --hard main
```

Source: [`git`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/git.md#i-see--head).
