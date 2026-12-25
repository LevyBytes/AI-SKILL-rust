# No-merge policy, and undoing a merge commit made by accident

## Troubleshooting git issues

You don't need to clone `rust-lang/rust` from scratch if it's out of date!
Even if you think you've messed it up beyond repair, there are ways to fix
the git state that don't require downloading the whole repository again.
Here are some common issues you might run into:

## I made a merge commit by accident.

Git has two ways to update your branch with the newest changes: merging and rebasing.
Rust [uses rebasing](rebasing-and-conflicts.md#keeping-things-up-to-date).
If you make a merge commit, it's not too hard to fix: `git rebase -i upstream/main`.

See [Rebasing](rebasing-and-conflicts.md#rebasing) for more about rebasing.

## No-Merge Policy

The rust-lang/rust repo uses what is known as a "rebase workflow".
This means that merge commits in PRs are not accepted.
As a result, if you are running
`git merge` locally, chances are good that you should be rebasing instead.
Of course, this is not always true; if your merge will just be a fast-forward,
like the merges that `git pull` usually performs, then no merge commit is
created and you have nothing to worry about.
Running `git config merge.ff only` (this will apply the config to the local repo)
once will ensure that all the merges you perform are of this type, so that you
cannot make a mistake.

There are a number of reasons for this decision, and like all others, it is a tradeoff.
The main advantage is the generally linear commit history.
This greatly simplifies bisecting and makes the history and commit log much easier
to follow and understand.

Source: [`git`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/git.md#troubleshooting-git-issues).
