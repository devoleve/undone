# Record for django/django@6220c445

## Revert commit 280ca147af9cdfce1ca9cb14cc3c5527ff6c7a02
https://github.com/django/django/commit/280ca147af9cdfce1ca9cb14cc3c5527ff6c7a02

```
Fixed #34484, Refs #34482 -- Reverted "Fixed #29186 -- Fixed pickling HttpRequest and subclasses."

This reverts commit 6220c445c40a6a7f4d442de8bde2628346153963.

Thanks Adam Johnson and Márton Salomváry for reports.
```

## Pull request #16755: Fixed #34484, Fixed #34482 -- Fixed cloning/deep cloning HttpRequest, HttpResponse, and their subclasses.
https://github.com/django/django/pull/16755

ticket-34482
ticket-34484

Regressions in d7f5bfd241666c0a76e90208da1e9ef81aec44db and 6220c445c40a6a7f4d442de8bde2628346153963.

Thanks Adam Johnson and Márton Salomváry for reports.

- @felixxm (2023-04-12T10:48:52Z): @adamchainz Thanks :+1: updated.

- @adamchainz (2023-04-12T10:52:08Z): Hopefully, we can restore picklea-bility in the future, but it will need to pass the new tests.

- @felixxm (2023-04-12T16:52:15Z): Thanks both for checking :+1: 

- review by @nessita [APPROVED]: Looks good, thank you!

## Issue #29186
not retrievable: HTTP Error 403: rate limit exceeded

## Issue #34482
not retrievable: HTTP Error 403: rate limit exceeded

## Issue #34484
not retrievable: HTTP Error 403: rate limit exceeded
