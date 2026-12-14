---
title: Upgrade and uninstall
order: 30
---

## Upgrade

```bash
bench get-app petty_cash --branch main
bench --site <site> migrate
bench build --app petty_cash
```

`after_migrate` re-adds the Customer Statement sidebar link if it is missing.

## From the single Petty Cash Settings

Earlier versions used one `Petty Cash Settings` document. The patch `petty_cash.patches.settings_to_float` converts it on migrate. If the old settings have a company and a petty cash account, and the company has a default cost centre with no float yet, it creates a float named after that cost centre with the old amounts, accounts, flags and templates. It then deletes the old template rows and the old settings. If the conditions are not met, no float is created and the old data is still removed, so check floats after migrating.

## Uninstall

```bash
bench --site <site> uninstall-app petty_cash
```

`before_uninstall` removes the Customer Statement link from every Custom Sidebar layer. Floats and vouchers stay in the database until deleted, and the vouchers remain ordinary Journal and Payment Entries.
