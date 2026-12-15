---
search:
  boost: 2
  keywords: maintenance order job ticket work request
---

# What is a work order?

A work order is a request or instruction to perform maintenance work. It's the central document that tracks everything about a maintenance job.

## Types of work orders
- **Corrective maintenance**: Fix something that broke
- **Preventive maintenance**: Scheduled routine maintenance
- **Predictive maintenance**: Work based on condition monitoring
- **Project work**: Installations, upgrades, modifications
- **Inspections**: Regular checks and assessments

## Why work orders matter
- Assign work to the correct people
- Track what work was done
- Record labor hours and costs
- Document parts used
- Maintain history of all maintenance
- Measure performance and productivity

## Work order lifecycle

A work order progresses through six sequential stages from initial creation to final historical closeout:

1. **Created**: The requester or the system creates the work order. It captures what needs to be done, where the work happens, how urgent it is, and any instructions the technician needs later.
2. **Approved**: The work is reviewed and approved, usually by a supervisor. Approval confirms that the job can move ahead, reserves planned items, and records planned cost and rate information.
3. **Assigned**: A supervisor or planner assigns the work to a technician. Before work starts, the planner checks that the assigned person has the schedule, instructions, parts, and tools needed.
4. **In Progress**: The technician starts the job and records updates. Labor, materials, services, and tools are recorded as physical work happens so the record stays accurate.
5. **Completed**: The technician documents labor, parts, and notes upon finishing the physical work. The record can still undergo final review or closeout.
6. **Closed**: A supervisor or planner usually reviews completion and closes the work order. If your administrator configures **Complete work** in IBM Maximo Mobile to set the status to **Closed**, the technician closes the work order by completing it. Closing finalizes the record, removes unused item reservations, and archives the job into maintenance history.

<img src="../../images/sample_work_order_lifecycle.svg" alt="Explained in body text" style="width: 100%; max-width: 680px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 1: The lifecycle of a work order in Maximo Application Suite Select</p>

A work order records maintenance work. It specifies what needs to be done, where the work happens, and which asset or location the work applies to.

For example, when you create a work order to **Inspect filler nozzles**, you link it to asset **Filler FL-02** and location **Filling Line 2**. The work order captures the work type, technician labor hours, and any replacement parts used, building an accurate maintenance history for that equipment.

To practice deciding between work order types, requests, and lifecycle stages, jump to [test your understanding](#test-yourself-work-order-type-service-request-or-lifecycle-stage).

Want to see how this connects to locations and assets? See [How do locations, assets, and work orders work together?](how-concepts-work-together.md)

## Creating a work order

You create a work order when work needs to be done. Start with a clear description of the work. Then add details such as the work type, the priority, and the asset and location. For example, you might create a work order for Inspect filler nozzles and link it to Filler FL-02.

Technicians can also create a work order from the field with the add button in the Technician app, for example when they find a problem on site.

`[SME confirmation required: Confirm the details you can add when you create a work order in Select.]`

## Naming work orders

**✓ Do**

- Let Maximo Application Suite Select create the work order number automatically. For example, let the system generate `WO-1042` instead of creating custom numbering schemes.
- Write the description as a clear, action-oriented summary. For example, write `Inspect filler nozzles` or `Replace seal on Batch Mixer MX-01`.

**✗ Don't**

- Don't use vague or one-word descriptions. For example, avoid `Broken`, `Need fix`, or `Leaking`.
- Don't treat the description and work type as the same thing. For example, do not write `Corrective maintenance` as the description; select `Corrective maintenance` as the work type and write `Replace worn drive belt` as the description.

## Work order vs. work request
- **Work request**: Someone reports a problem or need
- **Work order**: Approved request with assigned resources

Not all requests become work orders. Some may be rejected, combined, or deferred.

<span class="see-also"><img src="../../images/info_light_mode.png" class="no-lightbox info-icon" alt=""> <span class="see-also-text">Ready to work with work orders? See <a href="../../get-work-done/complete-work/complete-job.html">How do I complete a job?</a> for step-by-step guidance.</span></span>

---

## Test yourself: Work order type, service request, or lifecycle stage?

Decide whether each scenario describes a **corrective maintenance work order**, a **preventive maintenance record**, a **work request**, or a **completed status**. Expand the answer to check your understanding.

### Scenario 1: Defect discovered during routine inspection

During a scheduled monthly walk-through, a technician notices an oil leak on Gearbox GB-02 and needs to schedule a seal replacement next Tuesday.

<details markdown="1">
<summary>Show the answer</summary>

**Corrective maintenance (follow-up work order)**. The technician finishes the inspection, then generates a new corrective maintenance work order to track the unplanned repair, parts, and downtime history separately from the routine inspection.

</details>

### Scenario 2: Machine operator reporting an issue

An operator on the packaging line notices excessive vibration and wants maintenance to investigate, but does not know what parts or crafts are needed.

<details markdown="1">
<summary>Show the answer</summary>

**Work request (service request)**. The operator submits a request describing the symptom. A supervisor reviews, prioritizes, and approves the request before converting the request into a formal work order with labor and materials.

</details>

### Scenario 3: Setting the status after finishing physical work

A technician finishes replacing a conveyor belt, logs 2 hours of labor and the replacement belt part number, and is ready to submit the work. Which status does the technician set?

<details markdown="1">
<summary>Show the answer</summary>

**Completed status** (not closed). The technician marks the work order **Completed**. A supervisor or planner then reviews the logged hours and parts and sets the status to **Closed** to finalize costs. If your administrator configures **Complete work** in IBM Maximo Mobile to set the status to **Closed**, completing the work order also closes it.

</details>

### Scenario 4: Setting up routine recurring maintenance

Bearings on Spiral Freezer SF-01 must be greased every 90 days to prevent premature wear. Rather than manually creating a work order every three months, what should you set up?

<details markdown="1">
<summary>Show the answer</summary>

**Preventive maintenance (PM) record**. You set up a PM schedule linked to a standard job plan. The system then automatically generates the preventive maintenance work orders at the 90-day interval with required tasks and materials pre-populated.

</details>

---

## Related links
- [How do locations, assets, and work orders work together?](how-concepts-work-together.md)
- [Why can I manage work orders in more than one place?](why-apps-overlap.md)
- [How do I find my work?](../../get-work-done/complete-work/find-work.md)
- [How do I complete a job?](../../get-work-done/complete-work/complete-job.md)
- [How do I plan recurring maintenance?](../../get-work-done/plan-work/plan-recurring-maintenance.md)
- [How do I schedule work?](../../get-work-done/plan-work/schedule-work.md)
