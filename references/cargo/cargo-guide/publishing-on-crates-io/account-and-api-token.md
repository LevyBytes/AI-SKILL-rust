# Publishing on crates.io: before your first publish, account and API token

## Publishing on crates.io

Once you've got a library that you'd like to share with the world, it's time to
publish it on [crates.io](https://crates.io/)! Publishing a crate is when a specific
version is uploaded to be hosted on [crates.io](https://crates.io/).

Take care when publishing a crate, because a publish is
[generally permanent](https://crates.io/policies#package-ownership).
The version can never be overwritten, and the code cannot be deleted. There is
no limit to the number of versions which can be published, however.

## Before your first publish

First things first, you’ll need an account on [crates.io](https://crates.io/) to acquire
an API token. To do so, [visit the home page](https://crates.io/) and log in via a GitHub
account (required for now). You will also need to provide and verify your email
address on the [Account Settings](https://crates.io/settings/profile) page. Once
that is done [create an API token](https://crates.io/settings/tokens), make sure
you copy it. Once you leave the page you will not be able to see it again.

Then run the [`cargo login`](../../cargo-commands/publishing-commands/cargo-login-command.md) command.

```console
$ cargo login
```

Then at the prompt put in the token specified.

```console
please paste the API Token found on https://crates.io/me below
abcdefghijklmnopqrstuvwxyz012345
```

This command will inform Cargo of your API token and store it locally in your
`~/.cargo/credentials.toml`. Note that this token is a **secret** and should not be
shared with anyone else. If it leaks for any reason, you should revoke it
immediately.

> [!NOTE]
> The [`cargo logout`](../../cargo-commands/publishing-commands/cargo-logout-command.md) command can be used to remove the token from
> `credentials.toml`. This can be useful if you no longer need it stored on
> the local machine.

Source: [`publishing`](https://doc.rust-lang.org/1.100.1/cargo/reference/publishing.html).
