# Why aren't technicians using the system?

Low system adoption by maintenance technicians leads to delayed work order reporting, incomplete labor tracking, and missing failure records. When technicians avoid logging into the system, organizations revert to informal paper notes, spreadsheet logs, and verbal handoffs, which makes maintenance tracking unreliable.

Technicians generally bypass software not out of reluctance, but because of workflow friction: excessive required fields, confusing desktop interfaces on mobile tablets, slow network synchronization in shielded plant areas, or missing job instructions.

*Looking to verify field adoption readiness right away? [Skip to technician adoption checklist ↓](#technician-adoption-checklist)*

## Identifying adoption friction points

To resolve low adoption, diagnose where field workers encounter resistance in their daily maintenance routine.

### Table 1: Common adoption barriers and operational remedies

| Observed symptom | Root cause | Corrective action |
|---|---|---|
| **End of shift batch logging** | Work entry forms require too many clicks during active work | Deploy the Technician role-based app with streamlined card views instead of desktop forms |
| **Data loss complaints in shielded areas** | Wireless drops in refrigerated or concrete structures | Choose the data sync settings in Mobile Configuration so devices hold the data they need and sync when they return to coverage |
| **Vague work descriptions** | Free text fields with no structured checklist guidance | Attach standardized Job Plans with numbered task steps to preventive maintenance records |
| **Incomplete parts recording** | Finding storeroom item numbers is slow or difficult | Pre-load expected materials on job plans so technicians select staged items with a single tap |
| **Work orders left in progress** | Technicians forget to record stop times or final failure codes | Set up operational dashboard Work Queue cards that highlight open assignments directly to the team |

<img src="../../images/sample_adoption_mobile_pathway.svg" alt="Explained in body text" style="width: 100%; max-width: 680px; display: block; margin: 16px auto;">
<p class="figure-caption">Figure 1: Streamlined mobile workflow overcoming adoption barriers</p>

As shown in Figure 1, the streamlined mobile pathway overcomes adoption barriers across four connected elements:

1. **Step 1: Start shift**: The technician begins their workday and opens the mobile interface.
2. **Step 2: Mobile card views**: Concise card views replace complex desktop forms with touch-friendly assignment cards.
3. **Offline data caching**: When technicians work in shielded environments like the Cold Storage Room, the mobile app queues all transactions locally so technicians can keep working until they return to wireless network coverage.
4. **Pre-loaded job steps**: Structured task execution provides single-tap step check-offs and straightforward failure code selection directly on the device.

## Streamlining the user experience

Complex desktop screens designed for maintenance planners and database administrators create frustration when presented to field technicians wearing gloves or working on small screens.

### Switching from desktop forms to the Technician app

The dedicated Technician role-based app presents a clean card layout tailored to field execution. Technicians see assigned work orders, view attached equipment manuals, record meter readings, and log labor hours with minimal taps.

### 💡 Tip: Keep required fields to an absolute minimum
Audit the mandatory fields required to complete a work order. Every additional mandatory field increases the temptation for technicians to bypass the system or enter dummy placeholder data. Only enforce fields that directly drive regulatory compliance, failure tracking, or inventory reconciliation.

## Optimizing offline and mobile connectivity

In facilities like the Ice Cream Main Plant, technicians frequently work in heavily insulated areas such as the Cold Storage Room where cellular and WiFi signals cannot penetrate. If the mobile app requires constant connectivity, technicians abandon the device.

Technicians can view job instructions, complete inspection checklists, and record used parts without an active network connection. The device stores all transactions locally and synchronizes with the server when the technician re-enters network coverage.

### Choosing what data devices download

What a device downloads decides how long a sync takes. A device that holds only what the technician needs syncs faster over an intermittent wireless connection.

1. Open the **Mobile Configuration** application and select **Mobile properties**.
2. Under **Mobile foundation**, select **Default data sync settings**.
3. Set **Worklist data** to **Update recent changes** so a sync downloads only what is new. Set **Supporting data** the same way.
4. To avoid slow first-time downloads of large lookup data, such as assets and locations, turn on a preloaded database in **Preloaded Database**.

For all the settings, see [How do I configure IBM Maximo Mobile for my team?](../../get-work-done/setup-control/configure-maximo-mobile.md)

## Engaging technicians through better job preparation

Technicians actively embrace the system when it helps them complete repairs faster rather than acting as a digital time clock. When a work order opens with exact safety procedures, equipment location details, and pre-staged parts lists, the software becomes an indispensable tool.

### Table 2: Elements of high-value work order preparation

| Preparation element | Where configured | Direct technician benefit |
|---|---|---|
| **Equipment location tags** | Location / Service Address | Shows exact plant room and floor coordinates, eliminating wasted travel time |
| **Safety hazard warnings** | Job Plans | Alerts the technician to lockout and tagout requirements before opening panels |
| **Pre-specified spare parts** | Job Plans | Lists required replacement seals and gaskets with storeroom bin numbers |
| **Technical schematics** | Asset attachments | Provides instant access to wiring diagrams and parts lists directly on mobile devices |

## Technician adoption checklist

Use this checklist to evaluate whether your software setup supports smooth field adoption.

### Table 3: Field adoption readiness checklist

| Check | Item | What to verify |
|---|---|---|
| [ ] | Role-based app deployment | Technicians access assignments through the Technician app rather than desktop screens |
| [ ] | Offline sync readiness | Devices reliably store and sync records when working in zero-signal zones like cold storage rooms |
| [ ] | Minimal required fields | Only vital fields, such as actual hours and failure codes, are mandatory at work order completion |
| [ ] | Pre-loaded job plans | Recurring preventive work orders contain numbered tasks and material lists |
| [ ] | Document attachments | Equipment manuals and safety schematics are linked to asset records and visible on mobile devices |
| [ ] | Dashboard visibility | Supervisors review active work queues daily to assist technicians with blocked jobs |

## Related topics

- [How do I simplify workflows?](simplify-workflows.md)
- [How do I improve completion rates?](../improve-work/improve-completion-rates.md)
- [How do I make data reliable?](../improve-data/make-data-reliable.md)
