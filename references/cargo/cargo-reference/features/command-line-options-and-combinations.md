# Command-line feature options and testing feature combinations

## Command-line feature options

The following command-line flags can be used to control which features are
enabled:

* `--features` _FEATURES_: Enables the listed features. Multiple features may
  be separated with commas or spaces. If using spaces, be sure to use quotes
  around all the features if running Cargo from a shell (such as `--features "foo bar"`). If building multiple packages in a [workspace](../workspaces/root-package-and-virtual-manifest.md), the
  `package-name/feature-name` syntax can be used to specify features for
  specific workspace members.
* `--all-features`: Activates all features of all packages selected on the command line.
* `--no-default-features`: Does not activate the [`default`
  feature](default-feature.md) of the selected packages.

> [!NOTE]
> Check the individual subcommand documentation for details. Not all flags are available for all subcommands.

## Feature combinations

Because features are a form of conditional compilation, they require an exponential number of configurations and test cases to be 100% covered. By default, tests, docs, and other tooling such as [Clippy](https://github.com/rust-lang/rust-clippy) will only run with the default set of features.

We encourage you to consider your strategy and tooling in regards to different feature combinations --- Every project will have different requirements in conjunction with time, resources, and the cost-benefit of covering specific scenarios. Common configurations may be with / without default features, specific combinations of features, or all combinations of features.

Source: [`features`](https://doc.rust-lang.org/1.100.1/cargo/reference/features.html#command-line-feature-options).
