# Record for rails/rails@cac0e043

## Revert commit 01001028dfa01e5d038baf1a07758ad7acf2b7a8
https://github.com/rails/rails/commit/01001028dfa01e5d038baf1a07758ad7acf2b7a8

```
Revert "Reduce more Array object creations"

This reverts commit cac0e0431375073f4bebc5df8598bf79e863c086.

Reason: web-console gem expects the existence of `filter_proxy` and overrides this method
https://github.com/rails/web-console/blob/v4.2.0/lib/web_console/request.rb#L31-L36
```

## Pull request
none linked to the revert commit
