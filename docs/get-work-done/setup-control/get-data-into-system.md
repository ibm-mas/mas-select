---
search:
  boost: 2
  keywords: import data CSV Excel upload locations storerooms assets items inventory job plans meters PMs administrator data management
---

# How do I get data into the system?

Use the **Data Management** application to import existing records into IBM Maximo Application Suite Select from a CSV or Excel file. This is how you load locations, storerooms, items, assets, job plans, meters, and preventive maintenance (PM) schedules in bulk during setup or whenever you need to add or update large batches of data.

![Guided steps icon](../../images/guided_steps_final.png){ width="16" .no-lightbox } **Guided steps available:**
Prefer to learn in the application? When you start an onboarding tour from a **Getting started** card, Data Management opens with the appropriate template pre-selected. If you open Data Management directly from the navigation menu, follow the steps below and select the template specified in Table 1.

## 💡 Tips for success

- [Download the official template](#step-2-download-a-blank-template) for each data type first to ensure exact column names and formatting.
- Format ID columns as text in your spreadsheet application before entering data to prevent automatic number reformatting.
- Import records in the correct sequence. See [What is the correct load order?](correct-load-order.md).
- Run [optional validation](#step-5-optional-validate-your-file) before importing to catch missing fields or invalid references early.
- Keep your upload file under 500 KB (split larger files into smaller batches).

---

## Quick reference: Available upload templates

Each data type in Maximo Application Suite Select maps to an object structure template in Data Management:

### Table 1: Data types and upload templates

| Data type | Upload template / Object structure | What it represents |
|-----------|-----------------------------------|--------------------|
| **Locations** | Locations template | Physical places, facilities, buildings, areas, and functional locations |
| **Storerooms** | Locations template | Storeroom locations where inventory parts and supplies are stocked |
| **Items** | Items template | Master catalog definitions, part numbers, descriptions, and units of measure |
| **Assets** | Assets template | Equipment, machinery, and tools maintained by your team |
| **Job plans** | Job plans template | Standard operating procedures, labor hours, and required materials |
| **Meters** | Meters template | Continuous and characteristic meter definitions (runtime, pressure, temperature) |
| **Preventive Maintenance (PMs)** | PMs template | Recurring maintenance schedules, frequency intervals, and automated work triggers |

---

## What to do

Follow these steps in the desktop **Data Management** application to download templates, prepare records, and import your data.

### Step 1: Open Data Management and select object structure

1. In the **Find navigation item** field, search for **Data Management** and open it.
2. Click **Import data**.
3. In the **Object structure** field, select the template that matches the type of records you are loading (refer to [Table 1](#table-1-data-types-and-upload-templates) above). For example, choose the locations template when uploading locations or storerooms, or the items template when uploading inventory items.

### Step 2: Download a blank template

1. In the **Import data** dialog, click **Download template**.
2. Save the template to your local device.

### Step 3: Populate your template

1. Open the downloaded template in a spreadsheet application such as Microsoft Excel.
2. Enter your records according to the column headings. Ensure required fields (such as ID, description, and site) are populated.
3. Save the file in CSV or Excel (.xlsx) format.

### Step 4: Upload your file

1. Return to the **Import data** dialog in Data Management.
2. Drag and drop your prepared file into the upload zone, or click to browse and select it.

### Step 5: (Optional) Validate your file

1. Click **Validate** to check your file for formatting errors, missing required fields, or invalid parent relationships.
2. If validation flags any issues, correct the rows in your spreadsheet and upload the updated file.

### Step 6: Import your data

1. Click **Import** to start the data upload.
2. The system processes the rows and creates or updates your records.

---

## What success looks like

You've successfully imported your records when:

- The row status in Data Management displays **Completed**.
- Records appear immediately in their respective application (such as **Locations**, **Inventory**, or **Assets**).
- Hierarchies and parent-child relationships link correctly. If an import fails, see [How do I fix import errors?](why-does-asset-import-fail.md).

### If your file completes with errors

If the status shows **Completed with errors** or **Failed**:

1. Click the row in Data Management and download the error log.
2. Review the specific row numbers and error descriptions (such as missing parent records or invalid values).
3. Correct the failed rows in your spreadsheet file and re-upload them. For common error causes and solutions, see [How do I fix import errors?](why-does-asset-import-fail.md).

---

## Continue building your skills

### Recommended next step: Fix errors when an import fails

Not every import goes smoothly. Learn how to diagnose preview errors, correct source CSV rows, and re-import failed records.

[How do I fix import errors?](why-does-asset-import-fail.md)

### Related skills

- [What is the correct load order?](correct-load-order.md): Review the recommended five-step onboarding sequence.
- [How do I plan my location hierarchy?](plan-your-location-hierarchy.md): Plan your location structure and parent-child relationships before importing.
- [How do I plan my asset hierarchy?](plan-your-asset-hierarchy.md): Structure equipment systems, subassemblies, and maintainable components.
- [What metrics matter?](../../get-work-done/monitor-respond/what-metrics-matter.md): After your data is loaded, monitor asset and work performance on operational dashboards.

---

## Related links

- [Which data object do I use for each data type?](object-structure-data-types.md)
- [How do I prepare data for import?](prepare-data-for-import.md)
- [How do I fix import errors?](why-does-asset-import-fail.md)
- [Administrator: Add users](../../start-fast/first-task/administrator-first-task.md)
- [Inventory clerk: Issue a part](../../start-fast/first-task/inventory-clerk-first-task.md)
