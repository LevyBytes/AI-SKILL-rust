# PR lifecycle

- Open when running tidy, wording the description with `closes #123` and reading the first check results. [Before review: opening a PR, its description and CI](before-review.md).
- Open when a pull request gets no answer, or its status should change with `@rustbot ready` or `@rustbot author`. [PR review: choosing a reviewer with `r?` and waiting for reviews](requesting-and-waiting-for-reviews.md).
- Open when a pull request has merge conflicts, a `has-merge-commits` label or an outdated base. [Rebasing and keeping your branch up-to-date](rebasing-and-updating-the-branch.md).
- Open when a reviewer wrote `@bors r+` and the author asks what is tested next and how long it takes. [r+: approval, rollups and the merge queue](approval-with-r-plus.md).
- Open when a merged change must reach beta or stable, or caused a regression and has to be undone or disabled. [After merge: backports and reverting a PR](after-merge.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
