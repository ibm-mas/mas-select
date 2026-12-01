# Why can't I complete a work order?

You might see errors like "Status cannot be changed" or not see the Complete option at all.

*Looking to troubleshoot completion blockers right away? [Skip to completion blocker checklist ↓](#completion-blocker-checklist)*

## Find the cause step by step

Work through the checks in the figure from top to bottom. The first checks are ones you can fix yourself. The last check needs your supervisor or administrator. Your organization's setup decides which status changes and conditions apply, so a check might not apply to you.

<img src="../../images/decision_tree_complete_work_order.svg" alt="Explained in body text" style="width: 100%; max-width: 680px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 1: Decision tree for finding why a work order cannot be completed</p>

## Common causes

### You don't have permission

Your security group might not allow you to change work order status or complete work.

**What to do**: Contact your supervisor or system administrator to verify your permissions.

### Work order is not in the correct status

Your organization's setup decides which statuses a work order can be completed from. A status such as "In Progress" usually allows it. A status such as "Approved" or "On Hold" might not.

**What to do**: Check the current status. If it does not allow completion, change it to a status that does, such as "In Progress", before you try to complete the work order. If you are unsure which status to use, ask your supervisor.

### An approval or business rule is controlling status changes

Some organizations configure approval rules and requirements that control which status changes are allowed and when.

**What to do**: Complete any required prerequisite steps, or contact your supervisor if you're unsure what's required.

### Required data is missing

The system might require certain information before allowing completion:

- Labor hours must be entered
- Failure codes must be recorded: problem, cause, and remedy
- Materials or actuals must be documented

**What to do**: Check what information is required and add it before completing the work order.

---

## Why is the Complete status missing?

The Complete (COMP) status might be hidden by your organization's configuration.

### Status domain conditions

Your organization might have set up rules that hide the Complete status until certain conditions are met, such as:

- Labor transactions are entered
- All required fields are filled in
- Specific approval steps are completed

**What to do**: Enter all required information, or ask your supervisor what conditions must be met.

### Required prerequisites

Business rules can restrict which status transitions are available based on the current state and data of the work order.

**What to do**: Complete any outstanding prerequisites such as recording labor actuals or failure codes, or contact your supervisor for guidance.

---

## Why does completing fail even though work is done?

Completion can fail if required data is missing, even if the physical work is complete.

### Typical gaps

- **No labor transactions**: You must record the time spent on the work
- **No failure codes**: Problem, cause, and remedy codes might be required
- **Missing actuals or costs**: Materials used or other costs must be documented

**What to do**: Review the work order to ensure all required information is entered, then try completing again.

### 💡 Tip: Document as you go

Record labor, materials, and other information while doing the work, not after. This prevents completion delays and ensures accurate records.

---

## Why does a work order behave differently for different users?

Differences are usually caused by security groups or roles.

### What to check

- **Security permissions**: Different users might have different rights to change status, complete work, or initiate tasks
- **Site or application-level access**: Some users might have access to certain sites or applications that others don't

**What to do**: If you need different permissions, contact your system administrator.

---

## Completion blocker checklist

Use this checklist to identify and resolve blockers preventing work order completion:

### Table 1: Completion blocker checklist

| Check | Item | What to verify |
| :--- | :--- | :--- |
| [ ] | Work order status | Current work order status allows completion, such as INPRG. Statuses such as WAPPR, WSCHED, or WMATL might not |
| [ ] | Labor actuals entered | Actual labor hours with start and finish times are recorded for all assigned technicians |
| [ ] | Material actuals recorded | Materials and parts used on the job are issued and charged to the work order |
| [ ] | Child tasks completed | All child task assignments and mandatory inspection forms are marked completed |
| [ ] | Failure reporting complete | Problem, Cause, and Remedy codes are selected if the asset has a failure class assigned |
| [ ] | User security permission | User security group permits changing work order status to COMP |

---

## Related topics

- [How do I complete a job?](complete-job.md)
- [What if I can't complete a task?](cant-complete-task.md)
- [How do I find my work?](find-work.md)
---

## Still stuck?

If this page did not answer your question:

- **Browse all Q&A:** [Get answers](../../get-answers/index.md)
- **In the product:** Click the help icon (?) in the top right
- **For a specific field:** Click the field name or press Alt+F1
