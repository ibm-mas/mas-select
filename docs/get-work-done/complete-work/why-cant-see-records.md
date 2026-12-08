---
search:
  boost: 5
  keywords: no records cant see records can't see records empty list blank list records missing find records press enter filter hidden active filter search table list tab where are my records no data to display clear filter
---

# Why can't I see any records?

If an application displays an empty list or shows no records, you usually need to load the records by pressing Enter, or clear an active or hidden filter.

---

## Quick reference

### Table 1: Why records might not be visible and what to do

| What you see | Likely cause | What to do |
|---|---|---|
| Blank table when you first open the app | Applications open with an empty list by default to optimize performance. | Click into any field on the **List** tab and press **Enter** to load all records. |
| "No records found" or fewer records than expected | A filter is active in one or more columns (including columns scrolled out of view). | Click the **Clear Filter** icon (the filter with an **X**) on the table toolbar. |
| Blank list and no search boxes visible | The filter row was collapsed with **Ctrl+Z**, but its search criteria are still active. | Press **Ctrl+Z** to reopen the filter row, then click **Clear Filter**. |
| Only a specific subset of records appears | A saved query or default query is active. | Open the query menu in the top left and select **All Records**. |

---

## Step-by-step checks

### 1. Did you just open the application?

In Maximo Application Suite Select, applications do not load records automatically when opened. This prevents slow load times across large databases.

**What to do**:
1. Go to the **List** tab.
2. Click into any search field in the table header.
3. Leave the field blank and press **Enter**.
4. The list displays all records that you have permission to view.

---

### 2. Is a filter active or hidden?

If you ran a previous search, those filter terms remain active until you clear them. Additionally:
- **Off-screen columns:** A filter term in a column scrolled out of view still filters the entire table.
- **Hidden filter row:** If you closed the filter row (using **Ctrl+Z** or the **Filter** button), the filter fields disappear, but any search terms inside them **continue to filter your data in the background**.

**What to do**:
1. Check if search boxes are visible above the table columns. If not, press **Ctrl+Z** or click the **Filter** button on the table header to show them.
2. Click the **Clear Filter** icon (funnel with an **X**) on the table toolbar to clear all search fields across every column at the same time.
3. Press **Enter** to refresh the list with all records.

---

### 3. Is a saved query or default query applied?

If you opened an application from a Start Center chart or card, or if your user account has a default query assigned, the application automatically filters records based on that query.

**What to do**:
1. Look at the query selector at the top left of the **List** tab.
2. If a specific query name is selected (such as *My Assigned Work* or *High Priority*), click the dropdown menu.
3. Select **All Records** or choose a different query.

---

## Related topics

- [What keyboard shortcuts can I use?](../../start-fast/basics/keyboard-shortcuts.md)
- [How do I find my work?](find-work.md)
- [Why don't technicians see their assigned work?](../organize-people/why-cant-see-assigned-work.md)

---

## Still stuck?

If you still cannot see expected records:

- **Check permissions:** Confirm with your administrator that your security group has access to the site or organization where the records exist.
- **In the product:** Click the help icon (?) in the top right.
