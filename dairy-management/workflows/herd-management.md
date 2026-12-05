---
title: Herd management
order: 120
---

Herd management keeps three simple masters for your own animals: a [Breed](../reference/breed.md), a [Herd](../reference/herd.md) (a group at a farm site) and an [Animal](../reference/animal.md) identified by its tag. They are records for reference and reporting; milk collection and settlement do not depend on them.

## Prerequisites

- A [Farm Site](sites-centers-and-routes.md) (optional).

## 1. Breeds

Open `/desk/breed`. Enter the **Breed Name**, **Species** (Cattle, Goat, Sheep or Other) and optional **Productivity Notes**.

![Breed list](../images/herd-management-01-breed-list.png)

## 2. Herds

Open `/desk/herd`. Enter the **Herd Name**, **Company**, **Farm Site**, **Herd Type** (Milking, Dry, Heifers, Calves, Bulls, Maternity, Quarantine or Other), **Production Stage** and **Supervisor**.

![Herd list](../images/herd-management-05-herd-list.png)

![Herd form](../images/herd-management-02-herd-form.png)

## 3. Animals

Open `/desk/animal`. Enter the **Animal Tag** (stored upper-case, unique), **Sex**, and optionally the **Herd**, **Breed**, **Birth Date**, **Source Type**, **Mother Animal** and **Sire Reference**. When you pick a herd, the company and farm site are filled from it if empty. Status options are Draft, Active (default), Dry, Sold, Transferred, Culled and Dead; **Current Stage** options are Calf, Heifer, Bull, Cow, In Milk, Dry, Quarantine and Other.

![Animal list](../images/herd-management-03-animal-list.png)

![Animal form](../images/herd-management-04-animal-form.png)

The sample has the herd `Milking Herd A` and animals `LDF-001` to `LDF-003` of the breeds Friesian, Ayrshire and Jersey.

## What the system checks

A purchased animal needs a **Supplier**, an animal cannot be its own mother, the birth date cannot be in the future, and the herd and farm site must belong to the same company.

## Common errors

| Message | Fix |
|---|---|
| Supplier is required when Source Type is Purchased. | Select the supplier the animal was bought from. |
| Mother Animal cannot be the same record. | Select a different animal. |
| Birth Date cannot be in the future. | Correct the date. |
| Herd {0} belongs to company {1}, not {2}. | Use a herd of the same company. |
