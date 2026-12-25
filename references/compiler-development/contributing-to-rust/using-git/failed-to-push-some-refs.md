# "failed to push some refs" after a rebase

`git push` will not work properly and say something like this:

```console
 ! [rejected]        issue-xxxxx -> issue-xxxxx (non-fast-forward)
error: failed to push some refs to 'https://github.com/username/rust.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. Integrate the remote changes (e.g.
hint: 'git pull ...') before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

The advice this gives is incorrect!
Because of Rust's ["no-merge" policy](no-merge-policy-and-undoing-a-merge.md#no-merge-policy), the merge commit created by `git pull`
will not be allowed in the final PR, in addition to defeating the point of the rebase!
Use `git push --force-with-lease` instead.

Source: [`git`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/git.md#failed-to-push-some-refs).
