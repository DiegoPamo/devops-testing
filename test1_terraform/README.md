# Test 1 – Terraform

## What I did

Extended the base `main.tf` to create 30 files across 3 environments (QA, STG, PRD),
10 files each (file1.txt to file10.txt).

## How I did it

### `locals`

Defined environments and file numbers in one place. To add a new environment,
just add it to the list — nothing else needs to change.

### `setproduct`

Takes both lists and generates all possible combinations — every environment
paired with every file number, 30 pairs total. Same as two nested loops but in one function.

### `for_each`

With the 30 pairs ready, `for_each` creates one file per pair using unique keys
like `QA/file1`. If an environment is removed, Terraform knows exactly what to
destroy without touching the rest.

I also left a second solution commented in the file using nested `for` loops
with `merge` — does the same thing without `setproduct`.

## How to run

terraform init
terraform plan
terraform apply
