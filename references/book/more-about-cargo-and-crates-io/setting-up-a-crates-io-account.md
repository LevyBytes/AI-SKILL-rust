# Setting Up a Crates.io Account and `cargo login`

Before you can publish any crates, you need to create an account on
[crates.io](https://crates.io/) and get an API token. To do so,
visit the home page at [crates.io](https://crates.io/) and log
in via a GitHub account. (The GitHub account is currently a requirement, but
the site might support other ways of creating an account in the future.) Once
you’re logged in, visit your account settings at
[https://crates.io/me/](https://crates.io/me/) and retrieve your
API key. Then, run the `cargo login` command and paste your API key when prompted, like this:

```console
$ cargo login
abcdefghijklmnopqrstuvwxyz012345
```

This command will inform Cargo of your API token and store it locally in
_~/.cargo/credentials.toml_. Note that this token is a secret: Do not share
it with anyone else. If you do share it with anyone for any reason, you should
revoke it and generate a new token on [crates.io](https://crates.io/).

Source: [`ch14-02`](https://doc.rust-lang.org/1.100.1/book/ch14-02-publishing-to-crates-io.html#setting-up-a-cratesio-account).
