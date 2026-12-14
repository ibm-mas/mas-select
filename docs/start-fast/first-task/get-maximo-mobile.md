---
search:
  boost: 2
  keywords: download maximo mobile app technician supervisor inventory clerk mobile device iOS android get started sign in
---

# How do I get IBM Maximo Mobile?

With IBM Maximo Mobile, you can view assigned work, complete work orders, assign and approve tasks, issue parts, and update records directly from your phone or tablet.

Technicians, supervisors, and inventory clerks all use IBM Maximo Mobile in the field and storeroom.

!!! note
    IBM Maximo Mobile is also used with IBM Maximo Manage. If you see references to Maximo Manage, you can ignore them.

### 💡 Tip: Download the app before your first shift

- Download the app before your first shift, not during it.
- Sign in with the same credentials you use on the desktop.
- Sync your work list after signing in so your assignments are available on the device.

## What you need before you start

- A mobile device or tablet running iOS, Android, or Windows that meets the [device requirements](#check-your-device).
- Your Maximo Application Suite Select login credentials.
- Your administrator must have configured IBM Maximo Mobile for your team. If the app is not yet available, contact your administrator.

## Check your device

Make sure your device meets the requirements in Table 1 before you download the app. Keep your device updated to the latest operating system so you can continue to access the app store.

### Table 1: Device requirements for IBM Maximo Mobile

| Requirement | Details |
|---|---|
| Android | Version 11 or later |
| iOS | Version 14.3 or later |
| Windows | Windows 10 version 10.0.17763.0 or later, or Windows 11. The device must include the WebView2 Runtime. |
| Memory | At least 3 GB. Long inspection forms and maps that show many records may need more memory and processing power. |
| Storage | Varies with the amount of data the app downloads from the server. |
| Shared devices | Each user needs their own workspace and user profile. On iOS, the device must have a mobile device management solution installed, and PIN and biometric authentication must be available. |

## Download the app

1. On your device, open the **App Store** on iOS, **Google Play** on Android, or the **Microsoft Store** on Windows.
2. Search for **IBM Maximo Mobile**.
3. Download and install the app.

## Sign in

You must be online the first time you sign in so the app can download your data for working offline.

1. Open **IBM Maximo Mobile** on your device.
2. If asked for a server URL, enter the web address provided by your administrator. If they already set this up for you, you won't see this prompt.
3. Enter your username and password.
4. Tap **Sign in**.

## Sync your work

After you sign in for the first time, refresh your data to download your work. After that, refresh your data whenever you need new or changed work, because the app does not always update it for you. When you work offline, your changes are saved on your device and sent automatically the next time you connect.

### Refresh your data

1. In the app, tap the **Cloud** icon, then tap the **Filter** icon.
2. Choose the data to refresh. Choose **List data** for your work list, or **Supporting data** for records such as labor and materials.
3. Choose how much to download, as described in Table 2.
4. Go back to the **Data update** screen and tap the **Refresh data** icon.

### Table 2: Refresh options

| Option | What it does | When to use it |
|---|---|---|
| **Update recent changes** | Downloads new and changed items on your work list. It does not update child data for existing work, such as new attachments, asset description changes, or work logs. | You want the fastest refresh. |
| **Reload all data** | Replaces all record data on your device. | Something still looks out of date after you update recent changes. |
| **Do not download** | Downloads no data. | You want to skip a type of data. |

To refresh map data, choose **Map data** on the same screen. While the download runs, the app functions wait and you can't open them until it finishes.

`[SME confirmation required: Confirm the labels on the Data update screen in the app. The administrator settings in Mobile Configuration say Worklist data, Supporting data, and Map data, and Map data is a single Download map data checkbox. The Maximo Manage documentation says List data.]`

## Clear your logs

The app keeps a log of its activity, and the log grows over time. A large log can slow the app and complicate a support request, because old entries travel with the current ones. Clear your log on a regular schedule.

1. Open **IBM Maximo Mobile** and sign in.
2. After the data download finishes, open the Navigator.
3. Open the **Help and Support** tab, then the **Log Data** tab.
4. Tap the **Clear Log** icon, then tap **OK** to confirm.

If your administrator asks you for a log, save it before you clear it. On Android, open the overflow menu on the **Log Data** tab and choose **Save to folder**. Then choose where to save the file.

`[SME confirmation required: Confirm the Clear Log and Save to folder options are available in Select.]`

## What to do next

- [Technician: Complete a work order](technician-first-task.md): Complete your first work order using the app or desktop.
- [What happens when I'm offline in IBM Maximo Mobile?](../basics/what-happens-offline.md): Learn how the app works without a connection.
- [Why can't I see new work in IBM Maximo Mobile?](../../get-work-done/complete-work/why-cant-see-new-work-on-phone.md): Fix missing work on your device.
- [How do I find my work?](../../get-work-done/complete-work/find-work.md): Find and filter your assigned work queue.
- [What apps are in IBM Maximo Mobile?](../basics/other-mobile-apps.md): Overview of all role-based mobile applications.
- [How do I complete a work order?](../../get-work-done/complete-work/complete-job.md): Walk through the full work order completion workflow.

---

## Related links

- [Technician: Complete your first work order](technician-first-task.md)
- [How do I find my work?](../../get-work-done/complete-work/find-work.md)
- [How do I configure IBM Maximo Mobile for my team?](../../get-work-done/setup-control/configure-maximo-mobile.md)
