# Walkthrough: open a PR, review and feedback

## Open a PR

Follow the instructions in [PR lifecycle](../pr-lifecycle/before-review.md).

First, run the pre-push check if you didn't set it up earlier:

```sh
./x test tidy
```

Then, [open the PR](https://guides.github.com/activities/forking/#making-a-pull-request):

```
git switch --create issue-59333-test
git add tests/ui/lint/dead-code/type-alias-used-in-impl-59333.rs
git commit
git remote add personal https://github.com/YOUR_USERNAME_HERE/rust.git
git push --set-upstream personal issue-59333-test
```

## Review and feedback

See [PR lifecycle](../pr-lifecycle/before-review.md) for information about review and merging.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/walkthroughs/test.md#open-a-pr).
