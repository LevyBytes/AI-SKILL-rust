# Standard process: from branch to pushed pull request

Below is the normal procedure that you're likely to use for most minor changes and PRs:

 1. Ensure that you're making your changes on top of `main`: `git checkout main`.
 2. Get the latest changes from the Rust repo: `git pull upstream main --ff-only`.
 (see [No-Merge Policy](rebasing-and-conflicts.md#keeping-things-up-to-date) for more info about this).
 3. Make a new branch for your change: `git checkout -b issue-12345-fix`.
 4. Make some changes to the repo and test them.
 5. Stage your changes via `git add src/changed/file.rs src/another/change.rs`
 and then commit them with `git commit`.
 Of course, making intermediate commits may be a good idea as well.
 Avoid `git add .`, as it makes it too easy to
 unintentionally commit changes that should not be committed, such as submodule updates.
 You can use `git status` to check if there are any files you forgot to stage.
 6. Push your changes to your fork: `git push --set-upstream origin issue-12345-fix`
 (After adding commits, you can use `git push` and after rebasing or
pulling-and-rebasing, you can use `git push --force-with-lease`).
 7. [Open a PR](https://guides.github.com/activities/forking/#making-a-pull-request) from your fork to `rust-lang/rust`'s `main` branch.

If you end up needing to rebase and are hitting conflicts, see [Rebasing](rebasing-and-conflicts.md#rebasing).
If you want to track upstream while working on long-running feature/issue, see
[Keeping things up to date](rebasing-and-conflicts.md#keeping-things-up-to-date).

If your reviewer requests changes, the procedure for those changes looks much
the same, with some steps skipped:

 1. Ensure that you're making changes to the most recent version of your code:
 `git checkout issue-12345-fix`.
 2. Make, stage, and commit your additional changes just like before.
 3. Push those changes to your fork: `git push`.

Source: [`git`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/git.md#standard-process).
