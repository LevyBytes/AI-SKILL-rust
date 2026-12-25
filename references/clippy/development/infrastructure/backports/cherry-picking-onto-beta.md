# Cherry-picking a fix onto Rust's `beta` branch

## Preparation

> Note: All commands in this chapter will be run in the Rust clone.

Follow the instructions in [defining remotes](../releases/release-steps-and-remotes.md#defining-remotes) to define the `clippy-upstream`
remote in the Rust repository.

After that, fetch the remote with

```bash
git fetch clippy-upstream master
```

Then, switch to the `beta` branch:

```bash
git switch beta
git fetch upstream
git reset --hard upstream/beta
```

## Backport the changes

When a PR is merged with the GitHub merge queue, the PR is closed with the message

> \<PR title\> (#\<PR number\>)

This commit needs to be backported. To do that, find the `<sha1>` of that commit
and run the following command in the clone of the **Rust repository**:

```bash
git cherry-pick -m 1 `<sha1>`
```

Do this for all PRs that should be backported.

Source: [`backport`](https://doc.rust-lang.org/1.100.1/clippy/development/infrastructure/backport.html#preparation).
