# Record for clap-rs/clap@78e41f66

## Revert commit ecb282491a08fa0b3a16be16a8b1942c6cbae622
https://github.com/clap-rs/clap/commit/ecb282491a08fa0b3a16be16a8b1942c6cbae622

```
Revert "feat(help): Only print short when required"

Concern was raised over the alignment in #5963 and decided to defer this
for now.  This wasn't part of the original issue and hadn't been
discussed before.

This reverts commit 78e41f66665f89ceea5975ab6320cfd4524122f2.
```

## Pull request #5968: Revert "feat(help): Only print short when required"
https://github.com/clap-rs/clap/pull/5968

Concern was raised over the alignment in #5963 and decided to defer this for now.  This wasn't part of the original issue and hadn't been discussed before.

If someone wants to move this forward again, I'd recommend starting with an issue to discuss the trade offs.

This reverts commit 78e41f66665f89ceea5975ab6320cfd4524122f2.

<!--
Thanks for helping out!

Please link the appropriate issue from your PR.

If you don't have an issue, we'd recommend starting with one first so the PR can focus on the
implementation (unless its an obvious bug or documentation fix that will have
little conversation).
-->


## Issue #5963: fix(help): Align mixed argument types
https://github.com/clap-rs/clap/pull/5963
state: closed

Fixes the alignment of sections with mixed argument types, including those without short arguments. This is done by adding an extra 4 to the length of arguments that will show a short flag (by calling `fn short`) instead of trying to account for it elsewhere.

For example:

```
Options:
      --from <FROM_VER>  The version to upgrade from
  [TO_VER]           The version to upgrade to
```

Will now show as:

```
Options:
  --from <FROM_VER>  The version to upgrade from
  [TO_VER]           The version to upgrade to
```


Fixes #3835.

- @epage (2025-03-31T18:02:44Z): Thanks for working on this!

- @epage (2025-04-01T16:50:32Z): Thanks!

- @jcamiel (2025-04-02T07:10:01Z): Hi, it's obviously largely a matter of taste but I find the new alignment less pleasant when the help has many sections. 
With [Hurl](https://github.com/Orange-OpenSource/hurl):

## Previous help:

```
$ hurl --help   
Hurl, run and test HTTP requests with plain text

Usage: hurl [OPTIONS] [FILES]...

Arguments:
  [FILES]...  Set the input file to use

Options:
  -h, --help     Print help
  -V, --version  Print version

HTTP options:
      --aws-sigv4 <PROVIDER1[:PROVIDER2[:REGION[:SERVICE]]]>  Use AWS V4 signature authentication in the transfer
      --cacert <FILE>                                         CA certificate to verify peer against (PEM format)
  -E, --cert <CERTIFICATE[:PASSWORD]>                         Client certificate file and password
      --compressed                                            Request compressed response (using deflate or gzip)
      --connect-timeout <SECONDS>                             Maximum time allowed for connection [default: 300]
      --connect-to <HOST1:PORT1:HOST2:PORT2>                  For a request to the given HOST1:PORT1 pair, connect to HOST2:PORT2 instead
  -H, --header <HEADER>                                       Pass custom header(s) to server
  -0, --http1.0                                               Tell Hurl to use HTTP version 1.0
...
Output options:
      --color                  Colorize output
      --curl <FILE>            Export each request to a list of curl commands
      --error-format <FORMAT>  Control the format of error messages [default: short] [possible values: short, long]
  -i, --include                Include the HTTP headers in the output
      --json                   Output each Hurl file result to JSON
      --no-color               Do not colorize output
      --no-output              Suppress output. By default, Hurl outputs the body of the last response
  -o, --output <FILE>          Write to FILE instead of stdout
  -v, --verbose                Turn on verbose
      --very-verbose           Turn on verbose output, including HTTP response and libcurl logs

Run options:
      --continue-on-error              Continue executing requests even if an error occurs
      --delay <MILLISECONDS>           Sets delay before each request (aka sleep) [default: 0]
      --from-entry <ENTRY_NUMBER>      Execute Hurl file from ENTRY_NUMBER (starting at 1)
      --ignore-asserts                 Ignore asserts defined in the Hurl file
      --interactive                    Turn on interactive mode
      --jobs <NUM>                     Maximum number of parallel jobs
      --parallel                       Run files in parallel (default in test mode)
      --repeat <NUM>                   Repeat the input files sequence NUM times, -1 for infinite loop
      --retry <NUM>                    Maximum number of retries, 0 for no retries, -1 for unlimited retries
      --retry-interval <MILLISECONDS>  Interval in milliseconds before a retry [default: 1000]
      --secret <NAME=VALUE>            Define a variable which value is secret
      --test                           Activate test mode (use parallel execution)
      --to-entry <ENTRY_NUMBER>        Execute Hurl file to ENTRY_NUMBER (starting at 1)
      --variable <NAME=VALUE>          Define a variable
      --variables-file <FILE>          Define a properties file in which you define your variables
```

## New help:

```
$ hurl --help   
Hurl, run and test HTTP requests with plain text

Usage: hurl [OPTIONS] [FILES]...

Arguments:
  [FILES]...  Set the input file to use

Options:
  -h, --help     Print help
  -V, --version  Print version

HTTP options:
      --aws-sigv4 <PROVIDER1[:PROVIDER2[:REGION[:SERVICE]]]>  Use AWS V4 signature authentication in the transfer
      --cacert <FILE>                                         CA certificate to verify peer against (PEM format)
  -E, --cert <CERTIFICATE[:PASSWORD]>                         Client certificate file and password
      --compressed                                            Request compressed response (using deflate or gzip)
      --connect-timeout <SECONDS>                             Maximum time allowed for connection [default: 300]
      --connect-to <HOST1:PORT1:HOST2:PORT2>                  For a request to the given HOST1:PORT1 pair, connect to HOST2:PORT2 instead
  -H, --header <HEADER>                                       Pass custom header(s) to server
  -0, --http1.0                                               Tell Hurl to use HTTP version 1.0
...
Output options:
      --color                  Colorize output
      --curl <FILE>            Export each request to a list of curl commands
      --error-format <FORMAT>  Control the format of error messages [default: short] [possible values: short, long]
  -i, --include                Include the HTTP headers in the output
      --json                   Output each Hurl file result to JSON
      --no-color               Do not colorize output
      --no-output              Suppress output. By default, Hurl outputs the body of the last response
  -o, --output <FILE>          Write to FILE instead of stdout
  -v, --verbose                Turn on verbose
      --very-verbose           Turn on verbose output, including HTTP response and libcurl logs

Run options:
  --continue-on-error              Continue executing requests even if an error occurs
  --delay <MILLISECONDS>           Sets delay before each request (aka sleep) [default: 0]
  --from-entry <ENTRY_NUMBER>      Execute Hurl file from ENTRY_NUMBER (starting at 1)
  --ignore-asserts                 Ignore asserts defined in the Hurl file
  --interactive                    Turn on interactive mode
  --jobs <NUM>                     Maximum number of parallel jobs
  --parallel                       Run files in parallel (default in test mode)
  --repeat <NUM>                   Repeat the input files sequence NUM times, -1 for infinite loop
  --retry <NUM>                    Maximum number of retries, 0 for no retries, -1 for unlimited retries
```

The "Output options"  section and "Run options" section played better together when the long options where aligned, even if there are only long options in the second section. 

Note that I'm not asking for _any_ kind of customisation option here, just wanted to give my two cents ☺️










- @epage (2025-04-11T19:32:54Z): I had assumed it would be fine since we already don't align descriptions between sections.

I think I'll go ahead and revert that part for now and if someone wants to drive it forward still, I would recommend opening an issue for us to consider it.
