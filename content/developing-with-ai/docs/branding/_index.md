---
title: "Give agents your brand guidelines"
short: "Branding"
description: "Connect company and product guidelines to the brain so agents can choose the right words, components and artwork for each use."
layout: doc-topic
weight: 5
outputs: [HTML]
---

A brand profile records how your company or product should look and sound. Its design system describes how to apply those choices to individual components and materials. Use this guide to select the right profile, record approved sources and check one design against them.

## co-branding {#co-branding}

Use `co-branding` to draft or change a company or product profile. During [setup](../setup/#os-setup) you can choose company, product, both or skip. You can return to the decision later.

{{< usage "co-branding" >}}

Start with one approved sample or a guideline the team can access. Identify its owner, version and permitted uses. If you have no approved source, ask for a proposal and keep the open questions visible.

> Draft a profile from the guidance I’ve supplied. Show where the rules apply, which products would be affected and one concrete use. Flag missing approvals. Wait before saving.

## Decide what carries across products

Choose how each product relates to the company brand. The choice covers every repository that contributes to that product.

- **Inherit.** Use the company profile when one exists. You don’t need a product profile.
- **Extend.** Start with the company profile, then apply approved product additions and exceptions.
- **Stand alone.** Use the product’s own profile. Mandatory organization rules still apply.

In each profile, check the intended audience and voice, marks, colors and typefaces. Link the design system, component library and asset catalog where available. Name the people who approve exceptions. For each asset, record the source, version, rights, restrictions and required credit.

After approval, check `branding/index.md`. The brain’s `index.md` links to `branding/company.md` for company guidance. A product that extends the company brand or stands alone links from its own brief to a profile in `branding/products/`.

### Where to keep creative files

Setup asks about creative storage separately. You can connect a library, approve a private folder outside Git or decide later. Keep masters and videos in the library. Record its stable identifier and access contact in the brain. Library access alone grants no permission to publish.

## co-design-system {#co-design-system}

Use `co-design-system` to check a proposed or existing design. Give the agent the product, the intended use, the item to inspect and the approved reference for that medium.

{{< usage "co-design-system" >}}

For instance, a print button and a printed page may call for different artwork. If your component library specifies a printer icon, check the button’s accessible name, contrast and appearance at actual size. If your print guide specifies a one-color company mark, inspect a printed proof separately. Mark any check that still needs a physical sample.

### Check the choice in a fresh session

Ask [os-view](../brain/#view-the-brain) to open the design system for the product. Confirm the expected profiles, rules and asset versions. To inspect the profile paths directly, run `python3 scripts/branding.py --product SLUG` in the AI OS folder, replacing `SLUG` with the product’s short name.

An empty list means no profile is configured. A lookup error means the source is uncertain. Check the links before proceeding. If approved rules conflict or usage rights are unclear, pause the affected use and ask the owner. Design comparisons report discrepancies and leave the approved assets unchanged.
