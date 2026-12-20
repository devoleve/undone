# Record for cli/cli@ed2c322a

## Revert commit f4382d1345cf68a5e000a4f63c4e0f61531827cd
https://github.com/cli/cli/commit/f4382d1345cf68a5e000a4f63c4e0f61531827cd

```
Revert "Merge pull request #10384 from iamazeem/9798-gh-api-encode-package-name"

This reverts commit ed2c322a73f150fd424f4fd21b95edab7d129a2e, reversing
changes made to f019cf7cea157f40e1f08bcf5573ffa9f0e796ec.
```

## Pull request #10630: Revert "Merge pull request #10384 from iamazeem/9798-gh-api-encode-package-name"
https://github.com/cli/cli/pull/10630

## Description

This reverts https://github.com/cli/cli/pull/10384 which resulted in multiple issues being created:
 * https://github.com/cli/cli/issues/10592
 * https://github.com/cli/cli/issues/10628

We would like to release today with these issues fixed, and we have higher priorities than resolving the original issue: https://github.com/cli/cli/issues/9798. I will reopen that issues, and we will open contributions again in the hopes we can fix it for the next release.

- review by @andyfeller [APPROVED]: ![make-it-so](https://github.com/user-attachments/assets/7b6fea05-f1d9-42ef-8060-9de8d49c3d02)

Makes sense given the issues raised.  I'm going to do a little thinking on other Linux command-line utility designed to handle URL encoding.  I'm unsure where `gh` responsibility lays on this topic but I have some general concerns about original approach.

## Issue #10384: [gh api] Escape package name (URL encoding) for packages endpoint
https://github.com/cli/cli/pull/10384
state: closed

Fixes #9798.

According to the [REST API endpoints for packages](https://docs.github.com/en/rest/packages/packages?apiVersion=2022-11-28), the following endpoints need to be handled (duplicates removed):

```text
/orgs/{org}/packages/{package_type}/{package_name}
/orgs/{org}/packages/{package_type}/{package_name}/restore
/orgs/{org}/packages/{package_type}/{package_name}/versions
/orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}
/orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore
/user/packages/{package_type}/{package_name}
/user/packages/{package_type}/{package_name}/restore
/user/packages/{package_type}/{package_name}/versions
/user/packages/{package_type}/{package_name}/versions/{package_version_id}
/user/packages/{package_type}/{package_name}/versions/{package_version_id}/restore
/users/{username}/packages/{package_type}/{package_name}
/users/{username}/packages/{package_type}/{package_name}/restore
/users/{username}/packages/{package_type}/{package_name}/versions
/users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}
/users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore
```

where `package_type` can be one of:

```text
npm, maven, rubygems, docker, nuget, container
```

Usually, `docker` and `container` packages may have such naming conventions.
However, this PR handles all these package types, just to be sure.

Used regex to extract the package name:

- regex101: https://regex101.com/r/ftredu/1
- go playground: https://go.dev/play/p/6xK_iva7r-h

### Tests

- Packages for testing: https://github.com/Skarlso?ecosystem=container&tab=packages

```shell
# FAILURE
$ gh api /users/Skarlso/packages/container/helm/crd-bootstrap
{
  "message": "Not Found",
  "documentation_url": "https://docs.github.com/rest",
  "status": "404"
}
gh: Not Found (HTTP 404)

# SUCCESS
$ bin/gh api /users/Skarlso/packages/container/helm/crd-bootstrap
{
  "id": 6080213,
  "name": "helm/crd-bootstrap",
  "package_type": "container",
  ...
}
```

With `/versions` and `/versions/{package_version_id}`:

```shell
# FAILURE
$ gh api /users/Skarlso/packages/container/helm/crd-bootstrap/versions
{
  "message": "Not Found",
  "documentation_url": "https://docs.github.com/rest",
  "status": "404"
}
gh: Not Found (HTTP 404)

# SUCCESS
$ bin/gh api /users/Skarlso/packages/container/helm/crd-bootstrap/versions
[
  {
    "id": 331534419,
    "name": "sha256:b19cca6a3c790aa1a7df132112a778a41fff887fcdd08639276c2955f4b0e123",
    "url": "https://api.github.com/users/Skarlso/packages/container/helm%2Fcrd-bootstrap/versions/331534419",
    "package_html_url": "https://github.com/users/Skarlso/packages/container/package/helm%2Fcrd-bootstrap",
    "created_at": "2025-01-06T06:12:17Z",
    "updated_at": "2025-01-06T06:12:17Z",
    "description": "This is the official Helm chart for the Project crd-bootstrap.",
    "html_url": "https://github.com/users/Skarlso/packages/container/helm%2Fcrd-bootstrap/331534419",
    "metadata": {
      "package_type": "container",
      "container": {
        "tags": [
          "v0.9.9"
        ]
      }
    }
  },
  ...
]


# FAILURE
$ gh api /users/Skarlso/packages/container/helm/crd-bootstrap/versions/331534419
{
  "message": "Not Found",
  "documentation_url": "https://docs.github.com/rest",
  "status": "404"
}
gh: Not Found (HTTP 404)

# SUCCESS
$ bin/gh api /users/Skarlso/packages/container/helm/crd-bootstrap/versions/331534419
{
  "id": 331534419,
  "name": "sha256:b19cca6a3c790aa1a7df132112a778a41fff887fcdd08639276c2955f4b0e123",
  "url": "https://api.github.com/users/Skarlso/packages/container/helm%2Fcrd-bootstrap/versions/331534419",
  "package_html_url": "https://github.com/users/Skarlso/packages/container/package/helm%2Fcrd-bootstrap",
  "created_at": "2025-01-06T06:12:17Z",
  "updated_at": "2025-01-06T06:12:17Z",
  "description": "This is the official Helm chart for the Project crd-bootstrap.",
  "html_url": "https://github.com/users/Skarlso/packages/container/helm%2Fcrd-bootstrap/331534419",
  "metadata": {
    "package_type": "container",
    "container": {
      "tags": [
        "v0.9.9"
      ]
    }
  }
}
```

- @jtmcg (2025-02-21T18:01:19Z): Somehow I missed this PR. Sorry @iamazeem. Either way, I think we're calling a pause on `gh api` changes for at least a week (but probably longer). The team is meeting to discuss next week, so I'll update you then. To set expectations, I find it most likely that we close this and come back to it after we invest some time into this command as a team.

Also, I'm curious as to why this isn't just URL encoding everything. Admittedly, I haven't dug deeply into this yet, but I would have just expected we could get away with universally encoding all paths we're given in this command.

- @iamazeem (2025-02-21T18:07:49Z): > Somehow I missed this PR. Sorry @iamazeem. Either way, I think we're calling a pause on `gh api` changes for at least a week (but probably longer). The team is meeting to discuss next week, so I'll update you then. To set expectations, I find it most likely that we close this and come back to it after we invest some time into this command as a team.

No worries. Take your time. :+1: 

> Also, I'm curious as to why this isn't just URL encoding everything. Admittedly, I haven't dug deeply into this yet, but I would have just expected we could get away with universally encoding all paths we're given in this command.

That doesn't work.
Already tested and verified that.
GitHub API has other similar instances where the slashes need to be URL encoded.
I saw one recently but can't remember which one was it. I'll share it later when I find it.

- @iamazeem (2025-02-24T11:32:36Z): @jtmcg: Here are other such instances where `url.QueryEscape` is being used in a similar scenario:
https://github.com/search?q=repo%3Acli%2Fcli%20%22url.QueryEscape%22&type=code

- @williammartin (2025-03-18T12:28:28Z): I've reverted this PR: https://github.com/cli/cli/pull/10630
