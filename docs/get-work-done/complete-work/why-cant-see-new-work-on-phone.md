---
search:
  boost: 2
  keywords: cant see new work phone mobile not syncing offline session expired assigned work missing sync maximo mobile troubleshoot download error diagnostics
---

# Why can't I see new work in IBM Maximo Mobile?

You were assigned a work order, but it does not appear in IBM Maximo Mobile. In most cases, the app is offline, your session has expired, or you have not refreshed your data.

## Find the cause step by step

Work through the checks in the figure from top to bottom. The first three checks are on your device, and you can fix them yourself. The last two need your supervisor or your administrator.

<img src="../../images/decision_tree_mobile_new_work.svg" alt="Explained in body text" style="width: 100%; max-width: 680px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 1: Decision tree for finding why new work is missing in IBM Maximo Mobile</p>

## Quick reference

### Table 1: Causes and what to do

| Cause | What to do |
|-------|------------|
| The device is offline | Check your connection, then refresh your data. |
| Your session has expired | Select the cloud icon to sign in again. |
| You have not refreshed your data | Refresh your data. |
| The work order is not assigned to you | Ask your supervisor to check the assignment. |
| Your administrator turned off data download | Ask your administrator to check the data sync settings. |

## Likely causes

### The device is offline

IBM Maximo Mobile treats your device as offline when it is in airplane mode, the network adapter is turned off, the network bandwidth is low, the server cannot be reached, or your sign-in session has expired. While the device is offline, the app shows the data that is stored on the device and cannot receive new work.

**What to do**: Move to a place with a better connection, or turn off airplane mode. When the connection returns, refresh your data to download new work. For more information, see [What happens when I'm offline in IBM Maximo Mobile?](../../start-fast/basics/what-happens-offline.md)

### Your session has expired

After your session expires, the app asks you to sign in again. Until you do, you work offline and new work does not arrive.

**What to do**: Select the cloud icon on the app screen and sign in again.

### You have not refreshed your data

The app does not always update your work on its own. If you were assigned work a moment ago, it might not have arrived yet.

**What to do**: Tap the **Cloud** icon, tap the **Filter** icon, choose **Update recent changes**, and refresh the data. Then check your assigned work again. If the work is still missing, choose **Reload all data**. For the full steps, see [Refresh your data](../../start-fast/first-task/get-maximo-mobile.md#refresh-your-data).

### The work order is not assigned to you

The work order might be assigned to another person, or it might not be in a status that appears in your assigned work.

**What to do**: Check the work order on the desktop, or ask your supervisor. For causes that apply on the desktop too, see [Why don't technicians see their assigned work?](../organize-people/why-cant-see-assigned-work.md)

### Your administrator turned off data download

Administrators set which data IBM Maximo Mobile downloads to devices. If **Worklist data** is set to **Do not download**, new work does not appear after a sync.

**What to do**: Ask your administrator to check the data sync settings. For administrators, see [How do I configure IBM Maximo Mobile for my team?](../setup-control/configure-maximo-mobile.md)

## If a data download shows an error

When a data download fails, IBM Maximo Mobile shows an error message in the Navigator. The message has details about what failed.

**What to do**: Tap the error message to read the details, then tap **Perform diagnostics**. Send the diagnostics report to your administrator. If the error appears after a large download, ask your administrator to reduce what your device downloads. For the settings, see [Choosing what data devices download](../../improve-results/improve-adoption/technicians-not-using.md#choosing-what-data-devices-download).

`[SME confirmation required: Confirm that the error message in the Navigator and Perform diagnostics are available in Maximo Application Suite Select, and what the diagnostics report covers.]`

## Notifications about new work

Push notifications arrive only when you have an active session and have not signed out of the app. If you are not getting notifications, sign in again. For administrators, see [When users receive push notifications](../setup-control/automate-communication.md#when-users-receive-push-notifications).

## What to do next

- [How do I find my work?](find-work.md): Find your assigned work on the desktop and in IBM Maximo Mobile.
- [How do I get IBM Maximo Mobile?](../../start-fast/first-task/get-maximo-mobile.md): Sign in and sync.

---

## Related topics

- [What happens when I'm offline in IBM Maximo Mobile?](../../start-fast/basics/what-happens-offline.md)
- [Why don't technicians see their assigned work?](../organize-people/why-cant-see-assigned-work.md)
- [How do I complete a work order?](complete-job.md)

---

## Still stuck?

If this page did not answer your question:

- **Browse all Q&A:** [Get answers](../../get-answers/index.md)
- **In the product:** Click the help icon (?) in the top right
