---
search:
  boost: 2
  keywords: failure hierarchy failure class problem cause remedy plan design unknown failure codes
---

# How do I plan my failure hierarchy?

Your failure hierarchy is the list of choices a technician sees when recording why equipment failed. It starts with a failure class, such as `PUMPS`, and continues down to the problem, the cause, and the remedy.

Failure classes are reference data, so they must exist before you load assets or locations that use them, as outlined in [What is the correct load order?](correct-load-order.md). To build the hierarchy in the Failure Codes application, see [How do I set up failure codes?](set-up-failure-codes.md)

*Looking to verify your failure hierarchy plan right away? [Skip to failure hierarchy planning checklist ↓](#failure-hierarchy-planning-checklist)*

## Why plan a failure hierarchy?

A well defined failure hierarchy is important, and it is easier to set up now than to correct later.

With a well defined hierarchy, you can:

- See whether the same problem keeps happening.
- Find the cause behind repeat failures.
- Learn which remedy actually fixes a problem.
- Compare failures across similar equipment.

Start with the questions you want your history to answer. If you want to know which pumps leak and why, your pump failure class needs specific leak problems and causes for technicians to choose from.

The number of assets or users in your operation does not change this. What matters is whether you want to learn from your failure history.

<div class="video-embed" markdown="1">
<img src="../../images/video_placeholder_failure_hierarchy.svg" alt="Video preview: Building an effective failure hierarchy (about 2 minutes)." style="width: 100%; border-radius: 4px; display: block;">
</div>
<p class="video-caption">Video 1: Building an effective failure hierarchy (about 2 minutes). <em>[Video in production, placeholder preview for design review]</em></p>

## Core principles for planning your hierarchy

Before building failure codes in the system, follow these five best practices with your maintenance planners, reliability engineers, and technicians.

### 1. Start with equipment families, not individual machines

A failure class identifies a family of equipment that fails in similar ways, such as pumps, motors, conveyors, refrigeration, or electrical equipment.

Keep your first list focused on 5 to 10 major equipment families. Do not create a failure class for every machine model. Many models in a family share the same problems, causes, and remedies, so one class serves them all.

### Quick test: Should this be a failure class?

Create a failure class only if all of the following are true:

- The equipment in it fails in similar ways.
- You want to compare failures across that equipment.
- You can assign the class to many assets.

If two groups differ only by model or manufacturer, use one class for both.

### 2. Describe problems by what a technician can observe

A problem is the symptom someone sees or measures. Use specific physical symptoms, such as "High vibration", "Overheating", "Jammed", or "Leaking".

Do not create problems named "Broken", "Damaged", or "Failed". They do not tell you what to investigate, and they group unlike failures together.

### 3. Link every problem to real causes and remedies

The cause is why the problem happened. The remedy is what fixed it. Define both for every problem you expect.

Do not leave out remedies. If you record only what broke, you cannot see which repair works best. If the same problem and cause keep returning with different remedies, the remedy history shows which fix lasts.

### 4. Do not create a catch-all value that goes first

Avoid a value named "Unknown" at the top of a problem, cause, or remedy list. If it is the first choice, users can pick it every time, and your history stops showing what is failing.

Instead, define specific values for the failures you expect. When you find a gap, add a new value to the hierarchy. A short, specific list is better than a long list with a default.

### 💡 Tip: Reuse branches

Many equipment types share the same failure paths. Instead of typing the same problems, causes, and remedies for every class, use the **Copy Failure Hierarchy** action to duplicate branches from an existing failure class. Then adjust only what differs.

### 5. Plan which assets and locations get a failure class

The failure class on an asset is copied to its work orders, and it decides which problems, causes, and remedies a technician can choose. If the asset has no failure class, the Failure Reporting tab on the work order is empty.

Plan a failure class for every asset you maintain. You can also set a failure class on a location. If both the asset and the location on a work order have a failure class and they differ, the asset failure class takes precedence.

---

## What a good failure hierarchy looks like

In this sample ice cream plant, the pump failure class leads to specific problems, causes, and remedies:

- **PUMPS** is the failure class for all sanitary and utility pumps.
- **LEAK** and **HIGH_TEMP** are problems a technician can observe.
- **SEAL_WEAR** is a cause of the leak.
- **REPLACE_SEAL** and **FLUSH_LINE** are remedies for that cause.

<img src="../../images/sample_failure_code_hierarchy.svg" alt="Explained in body text" style="width: 100%; max-width: 680px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 1: Sample failure hierarchy for the PUMPS failure class</p>

For the full four-level structure with examples at each level, see [How do I set up failure codes?](set-up-failure-codes.md#the-four-tier-failure-hierarchy-architecture)

### Why this structure works

This hierarchy works because it gives technicians specific choices and gives planners data they can compare:

- **One class for the whole family**: Every pump uses `PUMPS`, so leaks on different pumps are counted together.
- **Observable problems**: A technician can match what they see to `LEAK` or `HIGH_TEMP` without guessing.
- **Specific causes**: `SEAL_WEAR` points planners to a part and a maintenance task.
- **Recorded remedies**: Each cause links to the repair that was done, so you can see what worked.
- **No default value**: Every list contains only real choices, so a record always says something useful.

---

## Spot the problem: test your plan

Review these common planning scenarios to test your understanding before building your own hierarchy.

### Problem 1: What does the data say about leaks?

The `LEAK` problem for pumps has three causes. The first cause in the list is `UNKNOWN`.

Figure 2 shows the `UNKNOWN` cause listed first, above `SEAL_WEAR` and `GASKET_FAILURE`.

<img src="../../images/sample_failure_hierarchy_unknown_first.svg" alt="Explained in body text" style="width: 100%; max-width: 480px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 2: Problem 1: UNKNOWN is the first cause in the list</p>

After a year, a reliability engineer reviews pump leaks. What do they find?

<details markdown="1">
<summary>Show the answer</summary>

Most leaks have the cause `UNKNOWN`. When it is the first choice, it is easy to pick every time, so the history cannot show whether seals or gaskets are failing.

**What to do instead:** Remove the catch-all value and define the causes you expect. Add a new cause when a technician finds one that is missing.

Figure 3 shows the same problem with only specific causes.

<img src="../../images/sample_failure_hierarchy_specific_causes.svg" alt="Explained in body text" style="width: 100%; max-width: 480px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 3: Solution 1: Specific causes for the LEAK problem</p>

</details>

### Problem 2: How many failure classes do the pumps need?

Your team has three pump models. A colleague suggests a failure class for each model so the history is more detailed.

Figure 4 shows a separate failure class for each pump model.

<img src="../../images/sample_failure_classes_per_model.svg" alt="Explained in body text" style="width: 100%; max-width: 480px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 4: Problem 2: A failure class for every pump model</p>

What goes wrong?

<details markdown="1">
<summary>Show the answer</summary>

Leaks on the three models are counted separately, so you cannot see how pumps fail as a family. You also have to build and maintain the same problems, causes, and remedies three times.

**What to do instead:** Use one failure class for the family. If one model has a problem the others do not, add that problem to the shared class.

Figure 5 shows one failure class for each equipment family.

<img src="../../images/sample_failure_classes_per_family.svg" alt="Explained in body text" style="width: 100%; max-width: 480px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 5: Solution 2: A failure class for each equipment family</p>

</details>

### Problem 3: Is a vague problem good enough?

A planner creates the problems `BROKEN` and `FAILED` for the pump class because technicians can always find one that applies.

What is the downside?

<details markdown="1">
<summary>Show the answer</summary>

Every kind of failure ends up under the same two problems, so the history cannot show which kinds of failure happen most. The cause and remedy lists under a vague problem also have to cover everything, which makes them long and unspecific.

**What to do instead:** Name problems after what a technician sees or measures, such as `LEAK`, `HIGH_TEMP`, `NOISE`, or `JAM`.

</details>

### Problem 4: Why is the Failure Reporting tab empty?

A technician completes a corrective work order for `Batch Mixer MX-01`. The Failure Reporting tab shows no problems, causes, or remedies to select.

What is the likely reason?

<details markdown="1">
<summary>Show the answer</summary>

The asset has no failure class. The failure class on a work order is copied from the asset, so with no class, there is nothing to navigate.

**What to do instead:** Plan a failure class for every asset you maintain, and verify it before technicians start recording failures. If the work order also has a location with a failure class, remember that the asset failure class takes precedence when both are set.

</details>

---

## Common planning mistakes

When designing a failure hierarchy, avoid these common mistakes:

- Creating a failure class for every individual machine model instead of every equipment family.
- Using vague problem names, such as *Broken*, *Damaged*, or *Failed*.
- Leaving out remedies, so you cannot see which repair works.
- Putting an *Unknown* value first in a problem, cause, or remedy list.
- Leaving assets without a failure class, so the Failure Reporting tab is empty.

A short hierarchy with specific choices is easier for technicians to use and gives more useful data than a long one with defaults.

---

## Failure hierarchy planning checklist

Before building your failure hierarchy in Maximo Application Suite Select, verify each requirement:

### Table 1: Failure hierarchy planning checklist

| Check | Planning item | What to verify |
|---|---|---|
| [ ] | **Equipment families** | Each failure class covers a family of equipment that fails in similar ways. The first list has about 5 to 10 classes. |
| [ ] | **Observable problems** | Problems describe symptoms a technician can see or measure, not *Broken* or *Failed*. |
| [ ] | **Causes and remedies** | Every problem has real causes, and every cause has at least one remedy. |
| [ ] | **No catch-all value** | No problem, cause, or remedy list starts with an *Unknown* value. |
| [ ] | **Reused branches** | Shared failure paths are copied between classes instead of retyped. |
| [ ] | **Failure class on every maintained asset** | Each asset you maintain has a planned failure class. If a work order has an asset and a location with different classes, the asset class applies. |

!!! warning "TODO: Confirm with a subject matter expert"
     [SME confirmation required: confirm how Maximo Application Suite Select orders the values in a problem, cause, or remedy list, whether any value is selected by default, and whether the Failure Codes application in Select includes an Unknown value that cannot be removed.]

---

## Continue building your skills

### Recommended next step: Set up failure codes

With your failure hierarchy planned, build it in the Failure Codes application and assign failure classes to your assets.

[How do I set up failure codes?](set-up-failure-codes.md)

### Related skills

- [What happens when an asset fails?](../manage-assets/asset-fails.md): See how technicians record problems, causes, and remedies on a work order.
- [How do I classify assets?](../manage-assets/classify-assets.md): Set the failure class on the asset record along with its classification.
- [How do I prepare data for import?](prepare-data-for-import.md): Check that failure classes exist before you load assets and locations.
- [What is the correct load order?](correct-load-order.md): Review the full five-step data onboarding roadmap.

---

## Related topics

- [How do I set up failure codes?](set-up-failure-codes.md)
- [What happens when an asset fails?](../manage-assets/asset-fails.md)
- [How do I reduce downtime?](../../improve-results/improve-work/reduce-downtime.md)
- [How do I make data reliable?](../../improve-results/improve-data/make-data-reliable.md)
- [How do I standardize across teams?](../../work-smarter/scale-operation/standardize-across-teams.md)
- [How do I plan my asset hierarchy?](plan-your-asset-hierarchy.md)
