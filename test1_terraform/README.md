# Test 1 – Terraform

## What I did

Extended the base `main.tf` to create 30 files across 3 environments (QA, STG, PRD),
with 10 files each (file1.txt to file10.txt).

## Why I did it this way

### `for_each` instead of `count`

`for_each` uses unique keys like `QA/file1`, so if an environment is removed,
Terraform knows exactly what to destroy without recreating unrelated resources.
`count` uses numeric indexes which causes unintended replacements when the list changes.

### `setproduct`

Generates the cartesian product of environments and file numbers, producing all
30 combinations dynamically without hardcoding any resource.

### `locals`

Centralizes the configuration. To add a new environment you only need to add
one entry to the `environments` list — nothing else changes.

## How to run

terraform init
terraform plan
terraform apply
