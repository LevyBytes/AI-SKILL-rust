# Working on multiple branches at the same time with `git worktree`

Working on multiple branches in parallel can be a little annoying,
since building the compiler on one branch will cause the old build and the incremental
compilation cache to be overwritten.
One solution would be to have multiple clones of the repository,
but that would mean storing the Git metadata multiple times,
and having to update each clone individually.

Fortunately, Git has a better solution called [worktrees](https://git-scm.com/docs/git-worktree).
This lets you create multiple "working trees", which all share the same Git database.
Moreover,
because all of the worktrees share the same object database, if you update a
branch (e.g. `main`) in any of them, you can use the new commits from any of the
worktrees.
One caveat, though, is that submodules do not get shared.
They will still be cloned multiple times.

Given you are inside the root directory for your Rust repository,
you can create a "linked working tree" in a new "rust2" directory by running the following command:

```bash
git worktree add ../rust2
```

Creating a new worktree for a new branch based on `main` looks like:

```bash
git worktree add -b my-feature ../rust2 main
```

You can then use that rust2 folder as a separate workspace for modifying and building `rustc`!

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#working-on-multiple-branches-at-the-same-time).
