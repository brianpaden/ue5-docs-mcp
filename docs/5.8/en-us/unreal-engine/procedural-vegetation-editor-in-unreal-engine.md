# Procedural Vegetation Editor (PVE)

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-vegetation-editor-in-unreal-engine

> Application Version: 5.8

PVE is a node-based vegetation creation tool built on PCG. You use it to create vegetation assets from scratch using one of three creation workflows.

## Supported creation workflows

- **Grower node** — the primary method. Grow vegetation from scratch based on pseudo-botanical principles.
- **Recursive Growth (Grafting)** — distributes pregrown plant structures (grafts) onto a host skeleton.
- **Import** — import existing vegetation meshes and extract PVE data from them.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Grower node is the primary workflow: a pseudo-botanical simulator that produces highly realistic results. Recursive scattering is also available through the Grafting node.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "In addition, PVE includes a broad selection of nodes for manipulating the skeletal output, most of which are non-destructive, procedural operations:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "<b>The Mesh Builder</b> dynamically constructs the mesh.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>The Foliage Palette and Foliage Distributor</b> together provide a flexible, non-destructive system for placing foliage on the trunk mesh.",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

The output of the system is a Nanite asset that uses the latest Nanite Foliage technology, including instancing, GPU-based skeletal-driven animation, and voxel representation in the distance.

## Important Changes (UE 5.7 → 5.8)

- **The Procedural Vegetation Preset Loader has been removed**. Similar functionality is provided through the Growth Data Loader and Profile Loader.
- **Importing foliage from an external source has been removed**. It is now handled by the more capable Foliage Distributor.
- **5.7 assets are not compatible with 5.8.** As a result of the changes above, assets made for PVE in UE 5.7 cannot be opened in 5.8.

```json
{
  "type": "callout",
  "callout_type": "alert",
  "blocks": [
    {
      "type": "paragraph",
      "content": "PVE is experimental. Substantial architectural changes can occur between releases. The 5.8 release was a significant departure from the previous release; maintaining parity with earlier releases would have compromised further development.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Node categories

| **Category** | **Contents** |
| --- | --- |
| **Import** | Import existing data. |
| **Growth** | Grower; Grafter Palette; Graft Distributor. |
| **Post Growth Modifier** | Modify the skeletal data without re-running the botanical simulation. |
| **Manual Editing** | Manual Edit (Trim, TRS); Object Avoidance (lets vegetation adapt to external objects). |
| **Meshing** | Build renderable geometry from a skeleton. |
| **Foliage** | Distribute pre-baked foliage meshes on the trunk mesh (Foliage Palette, Foliage Distributor). |
| **Export** | Bake graph outputs into renderable assets. |
| **Other helper nodes** | Bring in, export, or modify supporting data. |

## Enable the Plugin

PVE ships with Unreal Engine as an experimental plugin. It is not enabled by default and must be turned on for each project that uses it.

1. Open the project in the editor.
2. From the menu bar, select **Edit > Plugins**.
3. In the **Plugins** window, search for **Procedural Vegetation Editor**. It is listed under **Other** in the **Experimental** section.
4. Enable the checkbox next to it.
5. When prompted, click **Restart Now**. The editor closes and re-launches with the plugin loaded.

![Image](https://dev.epicgames.com/community/api/documentation/image/2ea5e52c-4d7f-4e0c-90d0-f2ae4095d5d3)

## Create a New Graph

PVE graphs are assets created from the Content Browser.

1. Right-click in the **Content Browser** and select **Foliage > Procedural Vegetation > Procedural Vegetation Graph**. Name and save the asset.
2. In the menu that appears, select a pre-made sample graph, or select **Create New Procedural Vegetation** to create a blank graph.
3. Double-click the new asset to open it. The editor opens in its own window.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "PVE graph output is viewable directly in the graph. Do not drop PVE graph output into the world — only exported assets should be added to the world.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## PVE Graph UI

![Image](https://dev.epicgames.com/community/api/documentation/image/95d978a0-4cbd-4993-8354-a0bb3a056d70)

The 5 main UI panels for PVE:

1. [The Graph](https://dev.epicgames.com/documentation/unreal-engine/procedural-vegetation-editor-in-unreal-engine?application_version=5.8#the-graph)
2. [The Viewport](https://dev.epicgames.com/documentation/unreal-engine/procedural-vegetation-editor-in-unreal-engine?application_version=5.8#the-viewport)
3. [Viewport Settings](https://dev.epicgames.com/documentation/unreal-engine/procedural-vegetation-editor-in-unreal-engine?application_version=5.8#4-3-nbsp-viewport-settings)
4. [Details Panel and Graph Parameters](https://dev.epicgames.com/documentation/unreal-engine/procedural-vegetation-editor-in-unreal-engine?application_version=5.8#details-panel-and-graph-parameters)
5. [Embedded SubGraphs](https://dev.epicgames.com/documentation/unreal-engine/procedural-vegetation-editor-in-unreal-engine?application_version=5.8#embedded-sub-graphs)

### The Graph

The graph is where the node network is located. A node is a visual representation of an operation, with input and output pins that connect operations together.

- **Add a node:** right-click or press Tab to open the node menu. Select a node from a category, or type the node name directly.
- **View a node’s output**: select the node. The viewport shows its output.
- **Lock the view to a node:** press Ctrl+L. A locked node shows a blue bar at the top of the viewport indicating which node the view is locked to. To unlock, reselect the locked node and press Ctrl+L again.
- **Nodes without a visualization:** not all nodes have a viewport visualization. Math and parameter nodes in particular have no viewable output of their own.
- **Connect nodes:** drag a wire from an output pin to an input pin (or vice versa). Incompatible pins will not form a wire. Dragging from a pin and releasing on empty space opens the node menu showing only compatible candidates — a useful way to find a valid input.
- **Break a connection:** hold Alt, then hold the left mouse button and drag across the wire.

### The Viewport

The viewport shows the output of the selected node, which is not necessarily the output of the graph. As in PCG, this allows inspection of intermediate output from node to node. The viewport behaves like other Unreal Engine viewports and offers the same navigation and shortcuts.

### Viewport Settings

Perspective options match Unreal Engine in general. When working on vegetation, it can help to reduce the **Field of View** from 90 to 35.

The **default viewstate** button selects the type of data to display. Available options are tied to specific nodes and render additional data as geometry:

- **Point data (default)** — view skeletons as trunks with their internal radius.
- **Point data + Foliage** — view the foliage used in the light and gravity computation, for better insight.

![Image](https://dev.epicgames.com/community/api/documentation/image/6460eb9c-3fee-4785-addb-6e13f64b56c9)

### Details Panel and Graph Parameters

The Details panel works like other node editors in Unreal Engine and is the main way to interact with the selected node. It is where the parameters that control a node’s internal behavior are set.

Some parameters may be grayed out for one of two reasons:

- **Disabled by another value** — a parameter can be disabled based on another parameter’s value. For example, on the Grower, **BranchPhyllotaxy** is hidden when **BranchPhyllotaxySameAsTrunk** is on. Turn the toggle off to reveal the disabled parameters.
- **Driven by an override** — PVE supports overrides via input pins. For example, the Grower has a **Phyllotaxy** input pin that takes a Phyllotaxy Settings node and drives those parameters in place of the Details panel values.

Most PVE parameters have a slider set to a reasonable range. Some parameters accept values higher than the slider maximum; others clamp the value back to the closest accepted value.

**Graph Parameters** holds parameters that can be promoted to a user at a higher level in a nested graph. Unlike Details panel parameters, these behave more like nodes that can drive logic in the network. This tab is relevant only when creating SubGraphs and Embedded SubGraphs

### Embedded SubGraphs

An Embedded SubGraph is a PVE graph nested inside another PVE graph, useful for organizing complex graphs or building tools.

- **SubGraph** — becomes an asset in the Content Browser and can be reused across multiple networks.
- **Embedded SubGraph** — exists only inside the current graph and is typically single-use: for organizing the network or building asset-specific tooling.

All Embedded SubGraphs for the current graph appear in this panel and can be created here. Drag an Embedded SubGraph from this panel into the node network to use it.

## Nodes

### Grower

The Grower is the most important addition in UE 5.8. It provides a botanical growth simulation that uses an advanced light-detection system together with plant hormones and phyllotactic properties to generate realistic growth.

![Image](https://dev.epicgames.com/community/api/documentation/image/507a2681-af84-473a-aca5-4e98df2e643f)

**Primary input ("in"):**

- A seed, to grow multiple plants simultaneously.
- The output of another Grower, to resume growth — useful for separating growth into stages with different properties, or for redirecting growth.
- The output of any node that produces a PVE-compatible skeleton, such as Extract From Mesh or a Graft workflow.

**Other inputs:** Settings-type input pins (for example, Grower Growth Settings) compartmentalize settings and make it possible to reuse them across multiple nodes that share the same properties, without reconfiguring an entire Grower. Settings nodes expose input pins for all their parameters and can drive logic from those parameters — particularly useful when building tools.

**Outputs:**

- **Growth Data (primary)** — typically used with the Mesh Builder to build geometry, and also consumed by most other skeletal node operations in PVE.
- **params** — contains all the settings the node currently holds. Use it with the Save Grower Preset node to save presets that can later be loaded into the node’s preset section.

**Key parameters:**

| **Parameter** | **Description** |
| --- | --- |
| **Cycles** | How many cycles (iterations) the Grower runs. This is not equivalent to years — the simulation emulates the output rather than running for 200+ cycles. |
| **Phyllotaxy** | The principal growth structure, such as the angle between parent and child and how many branches complete one full revolution. Can be set separately for trunk, branch, and foliage. The input pin accepts multiple Settings-type nodes, and each node determines its own target. Nodes that take multiple inputs like this use a different pin icon. |
| **Growth** | Basic growth information, such as segment length (Internode), incremental radius, plant length, and probability rates tied to gradients. |
| **Phototropism** | Controls how plants interact with the internal scene light. Phototropism (also a parameter here) refers to attraction to light or avoidance of occlusion. Also sets light sensitivity and how much light a plant requires before it begins to lose branches. |
| **Gravity** | How the plant is affected by gravity. Uses a beam-deflection model with control over stiffness, weight, wood density, and how much gravitational stress a plant can withstand. |
| **Bifurcations** | Controls codominant splits, where a branch tip splits into multiple branches, including when and how splits occur. |
| **Directional** | Basic settings for randomizing directions on top of the natural growth. |
| **Foliage** | Controls the foliage used in the simulation. Selects a mesh for all light calculations (a basic proxy is preferable, to avoid unnecessary cost in the ray-traced light system), and sets how quickly foliage is shed and how its scale develops over its lifespan. |
| **Auxin** | Controls apical dominance; requires fairly advanced botanical understanding. In general, it controls how far from a tip a lateral/axillary branch must wait before it is allowed to spawn — a key aspect of plants, particularly acropetal plants such as conifers. |

### Point Scatter

A general-purpose node that uses a PCG graph to scatter points. In PVE 5.8, its purpose is to initiate points for the Grower so that multiple plants can be grown at the same time. For more details, see [Seed Generator](https://dev.epicgames.com/documentation/unreal-engine/procedural-vegetation-editor-in-unreal-engine?application_version=5.8#seed-generator).

![Image](https://dev.epicgames.com/community/api/documentation/image/6c6d57e3-2af4-4336-96b6-fe76040f1ed6)

**Details:** A default PCG graph is provided. It controls the number of points and their size and position through noise, border distance, and other parametric data. Custom graphs can be used, and the default graph can be modified for specific needs.

**Output:** Point data, currently compatible only with the Seed Generator node.

### Seed Generator

Converts scatter point data into initial Grower data. It also allows modification of Grower-specific data, such as the primary direction of the seed and the direction in which branches start spawning.

![Image](https://dev.epicgames.com/community/api/documentation/image/4de8eb65-3e47-46c7-b1da-00907205b8d9)

**Primary input:** Point data from the Point Scatter node.

**Output:** Growth data that can connect directly to a Grower node for multi-plant growth.

### Mesh Builder

Meshes skeletons. Before this node, a visual representation is available, but it is not exportable or renderable outside the PV Editor. The Mesh Builder adds extensive control over the shape, radii, material assignment, and geometry construction of the meshed skeleton.

![Image](https://dev.epicgames.com/community/api/documentation/image/cd10d196-e7c5-4dd6-aecc-9086a86589df)

**Inputs:**

- **Primary input** — any node with a Grower-type output (not restricted to the Grower node itself).
- **Profile** — takes a Plant Profile Loader node. In the Mesh Builder, this is a 2D radial shape describing the trunk profile.
- **Trunk Texture Setup** — takes a Trunk Texture Setup node, containing the UV coordinates needed to use the trim sheet that node provides.

**Output:** Mesh-type data, used by the Export node and subsequent nodes.

**Key parameters:**

| **Parameter** | **Description** |
| --- | --- |
| **Skeleton Shaping** | Adds noise to the skeleton and/or smooths sharper edges. The Grower is a sparse representation; noise restores detail and irregularities it cannot provide. Shaping can be controlled per generation and stacked for various effects. |
| **Branch Radius** | Controls branch and trunk radius, based on the Da Vinci rule (the combined radius of branches stemming from a trunk equals the radius of that trunk). Most important is control over the overall radius of each generation and the falloff shape, which can be controlled by gradients. |
| **Profile Details** | Controls how profiles are applied, sweeping the profile over the skeleton’s branches — useful for emulating root flares at the base of the trunk. If Apply to Branches is disabled, the profile applies only to the trunk (main generation). If no profile is provided, a circle is the default. |
| **Mesh Details** | Controls trunk meshing. Segments are points along the spline; divisions are points on the sweeping profile. Segment reduction is the primary way to reduce segments, keeping points that contribute most to each spline’s shape and removing straight runs. Resolution can be reintroduced in areas of interest using the retention controls. |
| **Material Details** | Assigns materials to the trunk and branches. Material Mode sets how materials are assigned: by generation (default), by radius, or by age. Offset skips entries at the start of the trim sheet (typically arranged oldest to youngest); for a sapling, skip the starting generations. Enter the number of material slots to use. To use tiles from the trim sheet, enable Use Trunk Texture Setup to fetch data from the Trunk Texture Setup node. |
| **Displacement** | Currently a basic implementation that displaces vertices using a displacement image. |

### Trunk Texture Setup

Generates the tileable texture sheet and its supporting data. Texture sheets greatly reduce the draw calls required to render a tree — one of the most important steps for optimizing material cost in UE. A single sheet can be shared across multiple variations that share one material and its texture sets.

![Image](https://dev.epicgames.com/community/api/documentation/image/9806d01f-181e-42ad-9023-f682a86f7be0)

**Output:** TrunkTextureSetup-type data, used by the Mesh Builder’s Trunk Texture Setup input pin.

**Key parameters:**

| **Parameter** | **Description** |
| --- | --- |
| **Baked Textures** | Configures output data. For example, Prefix sets the leading text of texture names before descriptive properties are appended. This is also where the bake-out location for the resulting textures is set. |
| **Trunk Texture Setup** | Where the texture sheet is filled in. Generations are compiled into a single sheet, beginning with the first generation and adding subsequent generations in order. Select the texture channels associated with each generation; the number and types of channels should match across generations. Dilation adds padding on the sides to avoid texture bleeding at lower-resolution mips. The material slot expects a material instance whose texture channels match the parent material. |

### Foliage Distributor

Places foliage on the plant. Like the Mesh Builder, the Grower can show foliage in the viewport, but those are low-poly proxy models for the light simulation; they are never exported and are not renderable outside the PV Editor. This node distributes the final foliage geometry.

![Image](https://dev.epicgames.com/community/api/documentation/image/88507fd6-bef2-4f4e-97cc-de81dc97985f)

**Inputs:**

- **Primary input** — the output of a Mesh Builder node, or another Foliage Distributor (when chaining).
- **Foliage** — takes a Foliage Palette node, where spawn candidates are selected and assigned attributes for the distributor’s condition system.

**Usage note:** Foliage Distributors can be chained, and each step can target different elements. For example, distribute flowers on all tips, then distribute leaves in the next distributor, using chain masking to prevent foliage instances from overlapping.

**Distribution methods:**

- **Botanical distribution** — relies more on growth data to produce botanically plausible results.
- **Parametric distribution** — an easier way to create specific results, relying more on ramps and gradients.

**Key parameters:**

| **Parameter** | **Description** |
| --- | --- |
| **Parametric Settings** | Controls parametric distribution. Spacing distributes instances along the curve; the Branch Density parameter controls the total number of instances spawned. Relative Start and Relative End control where spawning begins and ends on the plant but do not change the number of branches. All ramps are relative to the modified start and end positions. |
| **Hormone Based Settings** | Uses hormone-based distribution. It uses the Ethylene levels from the Grower to control where foliage ends, but always starts from the tip. Distances use direct metrics for the spacing between instances, modifiable with the Instance Spacing Ramp. Instead of a total instance count, define max per branch; the resulting count depends heavily on parameter configuration. |
| **Vector Settings** | Shared between both methods. Offers high control over foliage orientation using a layered approach, stacking effects and blending between directions using ramps. Aim is the direction a leaf or branch points, root to tip. Face vector is which direction the top side of a leaf faces. Extreme configurations are possible but may produce odd results — for example, aiming leaves directly upward and facing them directly upward is contradictory. Aim is solved first, then face, so aim will be correct while face appears random. Random Roll, Pitch, and Yaw run on top of Aim and Face to add variation. |
| **Condition Settings** | Shared. The primary way to assign specific foliage to specific parts of the plant, pairing skeleton properties with the properties set in the Foliage Palette. Example: a dying brown branch with a light condition of 0.2 and a healthy green branch with 0.8 — enabling the light condition makes the distributor pick unhealthy foliage where light was low and healthy foliage where light was high; adjust the Offset parameter to make the plant overall healthier. Conditions can be combined, using weight to control the importance of each. |

### Foliage Palette

A support node for the Foliage Distributor. Selects the foliage to instance and sets the conditions used to place instances correctly on the tree.

![Image](https://dev.epicgames.com/community/api/documentation/image/94e2ee58-ea37-4109-9842-c496d6a28ab2)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Empty (null) instances can be spawned: opt out of selecting a mesh and enable Use as Mask. This is useful for creating negative space. For example, if all foliage has a height value of 0.5 and the null instance has 0.0, the lower section of the tree picks the null instance (when the height condition is enabled in the Foliage Distributor), leaving the lower plant bare.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Graft Distributor

Nearly identical to the Foliage Distributor, but operates over skeletons rather than foliage. It distributes smaller plant skeletons (Grafts) over larger plant skeletons (Hosts). This can be repeated to build larger branches or a combined large plant. Commonly known as recursive scattering, with added flexibility in the order of operations.

![Image](https://dev.epicgames.com/community/api/documentation/image/72286216-d7ac-40c7-b7fe-5985e5a18cb7)

**Example:** Use Extract From Image to get a branch structure from an image. Grow a tree with the Grower, then use the extracted branch as a graft and the grown tree as the host to extend growth. A small twig can then be grown and used as a new graft over the combined output. The order of operations can be any configuration.

**Inputs:**

- **Primary input** — a Grower-type input from any PVE node that operates before the mesher.
- **Graft** — takes a Graft Palette node (the counterpart to the Foliage Palette in the Foliage Distributor workflow).

### Graft Palette

Nearly identical to the Foliage Palette, but takes Grower data as input. Unlike the Foliage Palette, content is not loaded from the Content Browser; instead, add input pins that accept any Grower data.

![Image](https://dev.epicgames.com/community/api/documentation/image/638991d5-44ca-4d12-ba3b-efbf3713ee3c)

### Extract From Image

Extracts skeletons from images. The result is a native PVE skeleton that can be treated like any other PVE growth data. Useful for branches with structures that are hard to reproduce through botanical growth, or that require specific art direction.

![Image](https://dev.epicgames.com/community/api/documentation/image/bdec4f27-39d5-4c91-9d15-b9673dad61c1)

**Output:** By default, a single output pin combines all branches, which is not useful in PVE’s current state. Adding plants in the Plant Generation section creates additional pins, one per plant — these are the outputs to use with successive nodes.

**Key parameters:**

| **Parameter** | **Description** |
| --- | --- |
| **Texture** | The node’s starting point. By default it expects a black-and-white image where white is the area to extract from; this can be inverted. Input should be as binary as possible, with a clear distinction between inside and outside. Grayscale images should be level-adjusted for clear separation; white-level adjustment can compensate for soft edges. |
| **Image Trace** | Controls conversion of image to curves and how curves are treated before becoming geometry for path extraction. Sample resolution here is not the image resolution, but the resolution of a grid used to extract features. Smoothing iterations remove false positives where image noise is mistaken for branches. Simplification reduces segments on the resulting skeleton; keeping it low is generally better, aiming for parity with the host’s segment density in grafting workflows. This can also be done later in the Simplify node. |
| **Tip Detection** | Removes false-positive branch tips, or re-introduces points if the default algorithm removed too many. |
| **Plant Generation** | Generates plant skeletons; multiple skeletons can be extracted from one image. The main setting is the number of skeletons to extract. Root Position and Orientation are mostly driven by viewport interaction. Recommended: add one branch at a time. A handle appears in the viewport — left-click and drag to position the pivot, and left-click and drag the end point to orient until the branch is upright, then add another plant if needed. |

### Extract From Mesh

Like Extract From Image, produces a native PVE skeleton usable like any other PVE growth data. Powerful and simple to use: it takes any static mesh and extracts PVE growth data from it.

![Image](https://dev.epicgames.com/community/api/documentation/image/cf5c41ce-fd7a-41c9-997d-1e47e96295d5)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If the mesh has foliage, the foliage and trunk must use separate materials; select the trunk material to act as a mask for what the skeleton is extracted from. The node does not extract the foliage itself for reuse as instances — it focuses purely on skeletal data.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Post Growth Modifiers

Post Growth Modifier nodes modify the skeleton in a more parametric way. They are useful for substantial changes that should not affect the existing growth, and for building tools that operate at a granular level in a safe, non-destructive manner.

#### New in 5.8

##### Object Interaction

Brings external objects/geometry into the graph and lets the skeleton interact with them in several ways.

![Image](https://dev.epicgames.com/community/api/documentation/image/438fd75c-6563-4813-b028-b67235bb7766)

**Modes:**

- **Avoidance (default)** — one or more meshes that the plant avoids by going around, while still attempting to reach its rest state.
- **Trim Outside** — removes any part of the skeleton not enclosed by the geometry. Useful for fitting a plant within a shape the Grower could not achieve. Note: if a branch lower in the hierarchy is culled, its children are also removed.
- **Trim Inside** — the inverse of Trim Outside; removes branches inside a mesh. The mesh need not be solid — it only checks whether a point is closer to the front or back — so a plane is also valid.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Input mesh transforms do not need to be set manually. Viewport interaction is available — click the collision mesh to interact with, and a transformation gizmo appears.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

##### Manual Edit

Allows direct manipulation of the skeleton in multiple ways, providing a more artistic authoring approach alongside the parametric options. All edits use viewport interaction and require no manual parameter input.

![Image](https://dev.epicgames.com/community/api/documentation/image/d10545ed-a542-4595-9dfe-3628ad6a801d)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Manual edits are generally destructive; modifying data upstream is not intended.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

**Modes:**

- **TRS (Translation, Rotation, and Scale)** — edits have an associated falloff for gradual transitions, which can be eliminated for absolute behavior. Selection modes help target specific elements even with a diffuse selection.
- **Branch removal** — removes branches and, using Trim Branch, can cut at a segment rather than removing entire branches.

##### Recompute Point Scale

A companion to the extraction nodes. Extraction nodes attempt to extract radius from the source mesh/image, but miscalculations occur or the source radius may be undesirable.

![Image](https://dev.epicgames.com/community/api/documentation/image/05ecb45d-454d-4143-852c-6cbe6134f816)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Radius can be reshaped in the Mesh Builder, but when pairing with a Grower and resuming growth, it is generally better to modify the radius before resuming growth so it is evaluated correctly in the subsequent simulation.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

##### Rotate Branches

A companion to the extraction nodes, particularly Extract From Image. Skeletons extracted from images are too flat; Rotate Branches applies an alternating rotation to give the appearance of phyllotaxy on an otherwise two-dimensional structure. The rotation can be extensively modified and chained for additional effects.

![Image](https://dev.epicgames.com/community/api/documentation/image/e9df4ec8-f49a-48e9-a460-4a6ee5363515)

##### Simplify

The final companion node to the extraction nodes. Extraction can produce a very high-frequency skeleton with excessive points, causing unnecessary computation and a mismatch with growth data when resuming growth.

![Image](https://dev.epicgames.com/community/api/documentation/image/eba8a6b2-1581-4f20-ab4e-448fb79f5c17)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Uses a path-simplification algorithm to remove points that do not contribute to the overall shape, bringing the skeleton in line with the Grower’s output. High-frequency detail is better added later in the Mesh Builder.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

#### Carried over from 5.7

##### Carve

Shortens the plant or branches based on intrinsic data such as distance to the root point, radius, or distance to the ground. Useful for minor adjustments without major rework, and for parametric behavior when turning an asset into a parameter-driven tool.

![Image](https://dev.epicgames.com/community/api/documentation/image/6c27d780-179e-433a-8632-a3b7c0cdec0a)

##### Gravity

Applies a simplified gravity model as a post-operation — useful for adding gravitational pull to a skeleton or component without changing the Grower.

![Image](https://dev.epicgames.com/community/api/documentation/image/f7dd1f88-72f6-43e9-960e-3f5391f92b33)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Adjusting gravity in the Grower produces more realistic structures because it occurs during the simulation and affects how the plant grows, but it also makes results change drastically. The Gravity node adds gravity in a more parametric way that, while lower quality, behaves more predictably and is easier for minor modifications or tool building.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

##### Slope

A parametric way to emulate a tree growing on a slope, where the tree starts at an angle and grows more upright over time. This can be done in the Grower, but the Slope node is better for parametric assets that do not require that precision, offering a fast, predictable outcome.

![Image](https://dev.epicgames.com/community/api/documentation/image/a70b86e4-91de-4563-b505-86a1bc908cd2)

##### Scale

A basic operation that globally scales the skeletal structure and its associated data.

![Image](https://dev.epicgames.com/community/api/documentation/image/69692fc3-14fe-4e3d-b470-adf93c2965b2)

## Utility Nodes

Several PVE nodes do not directly modify growth, meshing, or foliage distribution; instead they bring in, export, or modify data. Some nodes are inherited from PCG and behave identically to their PCG counterparts.

### Export

Bakes PVE graph outputs into renderable geometry. It also binds the mesh to the skeleton and generates wind data.

![Image](https://dev.epicgames.com/community/api/documentation/image/46e88f10-ffd9-4122-89ca-aaa50514c043)

**Support:** Supports export to full Nanite Foliage, using the latest advancements such as skeletal deformations, assemblies, and voxelization, ready for use in a project and compatible with the Dynamic Wind plugin. Can also write geometry as a standard static mesh if needed.

**Primary input:** Mesh-type data provided by a Mesh Builder or subsequent nodes. Note: Grower data cannot be exported from the graph, as it holds only transient data.

### Bone Reduction

Similar to, but not the same as, the Simplify node. Bone Reduction is not related to the PVE growth-type skeleton; it refers to the bones on the animation skeleton. The default skeleton is generally too complex for real-time animation, and this node reduces its complexity.

![Image](https://dev.epicgames.com/community/api/documentation/image/4afcb63f-1ed7-4458-b353-72c641ca7361)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Uses a path-simplification algorithm; the only parameter is the delta that controls when a bone is removed.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Save Grower Preset

The method for generating custom presets. The preset is written to a data asset that can be loaded into a Grower — a good way to expand a preset library. A preset can be loaded into the Grower, modified, and written out as a new preset, or new presets can be generated from scratch.

![Image](https://dev.epicgames.com/community/api/documentation/image/17b66ac3-a336-47fb-9683-56d81ce95887)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Connects to the params output pin of a Grower node (visible by expanding the Grower node). It reads all parameters and evaluates any connected override nodes to get the final values written to the preset.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Profile Loader

Takes a Procedural Vegetation Plant Profile Data Asset. This data asset is based on a JSON file containing a list of arrays, each containing 100 distances from origin, describing a trunk profile. Most users are not expected to create these; a default data asset is provided with a wide range of shapes for shaping the trunk in the Mesh Builder.

![Image](https://dev.epicgames.com/community/api/documentation/image/b9786b8d-45f8-428d-8df2-f539c607aa7f)

**Output:** PlantProfile-type data, valid only with the Mesh Builder’s Plant Profile input pin.

### Growth Data Loader

An internal legacy node that supports MegaPlants generated in previous versions of PVE. Not intended for general use beyond data provided by updated MegaPlants. It replaces the Procedural Vegetation Preset Loader.

![Image](https://dev.epicgames.com/community/api/documentation/image/091611ef-3525-4dd3-b8e9-104306214db5)

**Output:** Growth data, for use with any PVE nodes that support that input type.
