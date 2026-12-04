---
search:
  boost: 2
  keywords: functional location area site area place
---

# What is a location?

A location is a physical place where work is performed or assets are installed. Locations help you organize and find equipment.

## Types of locations
- **Operating locations**: Where assets are installed and running
- **Storerooms**: Where parts and materials are kept
- **Service locations**: Customer premises or service areas
- **Staging areas**: Temporary locations for work preparation

## Why locations matter
- Find equipment quickly
- Organize maintenance by area
- Assign work by location
- Track costs by facility or department
- Plan work routes efficiently
- Manage access and safety

## Location hierarchy

<div style="width: 50%; float: right; margin-left: 20px; margin-bottom: 20px;">
<img src="../../images/sample_location_hierarchy.svg" alt="Explained in body text" style="width: 100%; display: block;">
<p class="figure-caption">Figure 1: Sample location hierarchy for an ice cream manufacturer</p>
</div>

A location is a place where work happens or where assets are installed. You can organize locations in a parent-child hierarchy to show how areas in a facility connect and to track work in the correct place.

In Figure 1, the top-level location is Ice cream main plant, which branches into three main areas:

- **Production building**: A parent location containing child locations Mixing room, Filling line room, and Packaging zone.
- **Cold storage**: A dedicated refrigerated facility directly under Ice cream main plant.
- **Main storeroom**: The primary parts inventory warehouse directly under Ice cream main plant.

A hierarchy is useful when you want to see all the work for a building or floor, or drill down to a single room. If you do not need either, you might not need one.

To decide whether you need a hierarchy and to plan your own, see [How do I plan my location hierarchy?](../../get-work-done/setup-control/plan-your-location-hierarchy.md)

Want to see how this connects to assets and work orders? See [How do locations, assets, and work orders work together?](how-concepts-work-together.md)

<div style="clear: both;"></div>

## Naming locations

**✓ Do**

- Use a unique location identifier
- Name locations so they make sense in the hierarchy
- Use location names for places, not equipment

**✗ Don't**

- Don't use the location name to represent the asset
- Don't mix place names and equipment names at the same hierarchy level without a clear reason

**Example names**: Ice Cream Plant A, Production Building, Mixing Room, Filling Line 2, Packaging Zone, Cold Storage, Main Storeroom.

## Location vs. asset
- **Location**: The place, such as Filling Line 2
- **Asset**: The equipment, such as Filler FL-02
- **Relationship**: Asset is installed at location

Some work orders are for locations, such as Clean production floor, rather than specific assets.

To practice distinguishing between them, jump to [test your understanding](#test-yourself-location-service-address-both-or-neither).

## Locations vs service addresses

Locations and service addresses work together but serve different purposes. A location represents an operational place. A service address provides the physical or geographic details needed to find it.

## Quick reference

### Table 1: Location terminology

| Term | What it is |
|------|------------|
| **Location** | An operational place where assets are used, stored, or repaired |
| **Service address** | The physical or geographic details needed to find that place or its associated assets |

---

### Table 2: Detailed comparison of locations vs service addresses

| Aspect | Location | Service address |
|--------|----------|-----------------|
| **Primary purpose** | Represents a place where assets are operated, stored, or repaired | Provides detailed physical or geographic information that helps people find an asset or location |
| **Role in the data model** | Supports asset tracking, work management, and the history of asset movements and performance at particular sites | Provides another way to search for assets and locations and helps direct field crews to where work must be performed |
| **Structure** | Can belong to one or more location systems, which organize locations into logical parent-child hierarchies. See [Can I organize the same locations more than one way?](../../get-work-done/setup-control/plan-your-location-hierarchy.md#can-i-organize-the-same-locations-more-than-one-way) | Can participate in an address system that establishes address ancestry and determines how addresses apply to child records |
| **Information stored** | Can include location type, status, associated assets, parent and child locations, and an associated service address | Can include an address code, street information, coordinates, directions, landmarks, and other detailed location information |
| **Relationship to assets** | Assets can be installed at or associated with the location | One service address can represent the position of one or more assets or physical locations |
| **Use on work records** | A location can identify where work is associated operationally | When work is created for an asset or location, its service address can be copied to the service request or work order |

### Example

Consider an ice-cream manufacturing plant:

- **Location: Packaging Line 2**: This record represents the operational place where equipment is installed and work is managed. It might be a child of the Packaging Area in the primary location hierarchy.
- **Service address: Building B, south entrance, second floor, coordinates X/Y**: This record provides the physical details that help a technician find Packaging Line 2.

The service address does not replace the location. It supplements the location with address, navigation, or geographic information.

### How they work together

A location can have an associated service address.

- You can add service addresses to assets, locations, work orders, and service requests.
- When work is created for an asset or location, the service address can be copied to the work order or service request.
- If an asset or location does not have its own service address, the system can use the address of the closest ancestor in the address hierarchy.
- A service address provides an additional way to find individual assets and locations, or groups of them.

---

## Test yourself: Location, service address, both, or neither?

Decide whether each scenario describes a **location**, a **service address**, **both**, or **neither** (such as an asset). Expand the answer to check your understanding.

### Scenario 1: Indoor packaging area

Packaging Line 2, where bottle filler BF-01 is installed and where quarterly maintenance costs are rolled up.

<details markdown="1">
<summary>Show the answer</summary>

**Location** (operating location). It represents an operational place in your facility hierarchy where equipment is installed and maintenance costs are tracked.

</details>

### Scenario 2: Remote pumping station

Pumping Station 4 sits on an unnumbered utility road 5 miles outside of town. Technicians need GPS coordinates, a gate access code, and turn-by-turn driving directions to find it.

<details markdown="1">
<summary>Show the answer</summary>

**Both**. You create a location record so it exists in your operational hierarchy for work orders and equipment tracking, and attach a service address to provide the GPS coordinates, directions, and access details for field crews.

</details>

### Scenario 3: Delivery dock physical address

100 Industrial Parkway, Dock Door 4, with landmark note "Enter through West Gate".

<details markdown="1">
<summary>Show the answer</summary>

**Service address**. It provides navigation, street, and landmark details rather than an operational branch in your maintenance hierarchy.

</details>

### Scenario 4: Backup emergency generator

A portable 50kW diesel generator with a serial number and hour meter that is stored in the warehouse and dispatched to whichever facility loses power.

<details markdown="1">
<summary>Show the answer</summary>

**Neither (this is an asset)**. Even though it moves around physical places, it is an individually tracked, serialized piece of equipment with its own maintenance history and runtime meter.

</details>

---

## Related links
- [What are the basic concepts?](what-are-basic-concepts.md)
- [What is an asset?](what-is-asset.md)
- [What is a work order?](what-is-work-order.md)
- [How do locations, assets, and work orders work together?](how-concepts-work-together.md)
- [How do I decide: location, asset, or spare part?](../../get-work-done/setup-control/decide-location-asset-spare-part.md)
- [How do I plan my location hierarchy?](../../get-work-done/setup-control/plan-your-location-hierarchy.md)

