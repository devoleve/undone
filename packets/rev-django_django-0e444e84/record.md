# Record for django/django@94e7f471

## Revert commit 0e444e84f87d174713a2aef0c4f9704ce2865586
https://github.com/django/django/commit/0e444e84f87d174713a2aef0c4f9704ce2865586

```
Fixed #34515 -- Made LocaleMiddleware prefer language from paths when i18n patterns are used.

Regression in 94e7f471c4edef845a4fe5e3160132997b4cca81.

This reverts commit 94e7f471c4edef845a4fe5e3160132997b4cca81
(refs #34069) and
partly reverts commit 3b4728310a7a64f8fcc548163b0aa5f98a5c78f5.

Thanks Anthony Baillard for the report.

Co-Authored-By: Sarah Boyce <42296566+sarahboyce@users.noreply.github.com>
```

## Pull request #16810: Fixed #34515 -- Made LocaleMiddleware prefer language from paths when i18n patterns are used.
https://github.com/django/django/pull/16810

ticket-34515

See [discussion](https://forum.djangoproject.com/t/django-behavior-on-translatable-url-patterns-i18n-patterns-when-prefix-default-language-false-is-used/20564/1).

- @felixxm (2023-04-28T06:57:00Z): I'm going to squash commits before merging.

- @aboutofpluto (2023-04-28T08:23:51Z): LGTM too, thanks a lot, I'll give a try as soon as I can!

- @felixxm (2023-05-02T04:05:11Z): Thanks for reviews :+1: 

- review by @sarahboyce [APPROVED]: LGTM! Thank you for picking this up :star: 

## Issue #34069
not retrievable: HTTP Error 404: Not Found

## Issue #34515
not retrievable: HTTP Error 404: Not Found
