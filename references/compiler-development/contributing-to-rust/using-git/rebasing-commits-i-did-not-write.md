# Git is trying to rebase commits I didn't write

If you see many commits in your rebase list, or merge commits, or commits by other people that you
didn't write, it likely means you're trying to rebase over the wrong branch.
For example, you may
have a `rust-lang/rust` remote `upstream`, but ran `git rebase origin/main` instead of `git rebase upstream/main`.
The fix is to abort the rebase and use the correct branch instead:

```console
git rebase --abort
git rebase --interactive upstream/main
```

Click here to see an example of rebasing over the wrong branch

![Interactive rebase over the wrong branch](../../../../assets/compiler-development/images/other-peoples-commits.png)

Source: [`git`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/git.md#git-is-trying-to-rebase-commits-i-didnt-write).
