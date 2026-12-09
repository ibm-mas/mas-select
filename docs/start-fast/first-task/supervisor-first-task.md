---
search:
  boost: 2
  keywords: supervisor manager foreman lead planner assign schedule track
---

# Supervisor: Create and assign a work order

Get started quickly with a task designed for supervisors like you. Learn the basics while accomplishing something useful.

Create a work order, assign it to a technician, and track its progress, for example, preventive maintenance for Spiral freezer SF-01.

When work needs your approval, you can also approve it from IBM Maximo Mobile.

[How do I get IBM Maximo Mobile?](get-maximo-mobile.md)

![Guided steps icon](../../images/guided_steps_final.png){ width="16" .no-lightbox } **Guided steps available:**
Prefer to learn in the application? Log in and open your Operational dashboard to follow guided steps for creating and assigning a work order.

The guided steps differ from the steps on this page. In the guided steps, you assign the work order to yourself and act as a technician, so that you can see the whole workflow. To create a work order as a supervisor normally does, follow the steps on this page and assign a technician on your team.

## Before you begin

Before you can create and assign a work order, the locations and assets that the work is for must exist in your system. Work orders are created for an asset or a location, so without them you have nothing to select.

- **Locations and assets prerequisite**: Locations and assets are imported or created first, usually by your administrator, through the [Data Management](../../get-work-done/setup-control/get-data-into-system.md) application on the desktop.
- **Load order**: Locations come before assets. See [What is the correct load order?](../../get-work-done/setup-control/correct-load-order.md)

### 💡 Tip: Balance workload and set clear expectations

- [Balance workload across your team](../../get-work-done/organize-people/assign-right-people.md)
- [Assign work based on skills and location](../../get-work-done/organize-people/assign-right-people.md)
- [Set clear expectations and deadlines](../../get-work-done/plan-work/schedule-work.md)
- [Check in regularly on work progress](../../get-work-done/complete-work/find-work.md)
- [Use dashboards to monitor team performance](../../get-work-done/monitor-respond/what-metrics-matter.md)

## What to do

You create, assign, and approve work orders in the Work orders application. Technicians then perform and record the work in the Technician app, which works the same on a desktop and in IBM Maximo Mobile.

1. Log into Maximo Application Suite Select.
2. In the **Find navigation item** field, search for **Work Orders** and open it.
3. Select **Create work order**, enter the description and the asset or location, such as Spiral freezer SF-01, and specify the priority and the target start and target finish dates.
4. Add any special instructions or safety notes in the long description, then select **Create**.
5. Open the new work order, which starts in the Waiting on approval status. Go to **Plans** and select **Edit resources**.
6. Select **Add labor or crew**, choose the technician who will do the work, and select **OK**. The technician must have a labor record to appear in the list.
7. Select **Actions** > **Change status**, choose the Approved status, and select **OK**. The work order is now ready for the technician.
8. Monitor progress on your Operational dashboard as the technician advances the status to In progress and Completed.
9. Review reported labor hours, parts usage, and technician notes, then change the status to **Closed** to finalize the work order.

## What success looks like

You've successfully created, assigned, and tracked your first work order when:

- Work order is created with clear details and the technician is assigned under **Plans**
- Technician can see the work order in their queue. If missing, see [Why don't technicians see their assigned work?](../../get-work-done/organize-people/why-cant-see-assigned-work.md)
- Start date and expectations are clear
- Work order progresses through statuses such as Approved, In progress, Completed, and Closed. If stuck, see [Why can't I update assignment status?](../../get-work-done/organize-people/why-cant-see-assigned-work.md#why-cant-i-update-assignment-status)
- You can monitor progress in real-time on your [Operational dashboard](../../get-work-done/monitor-respond/what-metrics-matter.md)
- Work is completed on time with good documentation
- You can review the completed work and change the status to **Closed**

**You'll know you're ready to move on when** you can create and assign work efficiently, balance workload across your team, and track multiple work orders simultaneously.

## Get IBM Maximo Mobile

Take your work with you. With IBM Maximo Mobile, you can assign and approve work from your phone or tablet, without being tied to a desk.

[How do I get IBM Maximo Mobile?](get-maximo-mobile.md)

After you've created, assigned, and tracked your first piece of work, you have the foundation for managing your whole team's workload the same way.

## Continue building your skills

### Know what work matters

Create job plans that standardize tasks, parts, and time estimates so every technician does the work the same way.

[How do I decide what work should be done?](../../get-work-done/plan-work/decide-what-work.md)

### Plan recurring maintenance

Stop creating work orders one at a time. Set up a schedule that generates them automatically for equipment that needs regular attention.

[How do I plan recurring maintenance?](../../get-work-done/plan-work/plan-recurring-maintenance.md)

### Schedule your team

Set up calendars and routes so work is assigned when people are available and inspections are grouped efficiently.

[How do I schedule work?](../../get-work-done/plan-work/schedule-work.md)

### Monitor performance

Track whether work is being completed on time, how much backlog your team carries, and where to intervene.

[What metrics matter?](../../get-work-done/monitor-respond/what-metrics-matter.md)

### When technicians can't see their work

If assigned work doesn't appear in a technician's queue, this article explains what to check.

[Why don't technicians see their assigned work?](../../get-work-done/organize-people/why-cant-see-assigned-work.md)

## Need help?

If you get stuck on your first task:

- Check [Getting work done](../../get-answers/getting-work-done.md) for answers to common questions
- Ask your administrator or experienced supervisor
- Review the basics in [What are the basic concepts?](../basics/what-are-basic-concepts.md)

### Common issues when assigning work

- [Why don't technicians see their assigned work?](../../get-work-done/organize-people/why-cant-see-assigned-work.md): Permission issues, cached sessions, or missing access
- [Why can't I update assignment status?](../../get-work-done/organize-people/why-cant-see-assigned-work.md#why-cant-i-update-assignment-status): Status sequence, date validation, or update errors

---

## Related links

- [How do I assign the correct people?](../../get-work-done/organize-people/assign-right-people.md)
- [How do I find my work?](../../get-work-done/complete-work/find-work.md)
- [What is a work order?](../basics/what-is-work-order.md)
- [What are the basic concepts?](../basics/what-are-basic-concepts.md)
