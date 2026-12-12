# Mesh Element Selection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mesh-element-selection-in-unreal-engine

> Application Version: 5.8

**Modeling Mode** provides the option for direct mesh element (topology) selection in Unreal Engine for a more consistent and optimized modeling workflow. Artists can use the **Mesh Element Selection** toolbar to select a mesh or mesh element and then invoke an operation without using an intermediate tool such as **PolyGroup Edit** or **Triangle Edit**.

[Video: V_74VztH](https://dev.epicgames.com/community/api/cms/videos/V_74VztH/embed.html)

Mesh elements consist of the following:

- Triangle
- Triangle vertex
- Triangle edge
- PolyGroup
- PolyGroup edge
- PolyGroup vertex

These elements represent the granular geometry that makes up your mesh. This workflow of selecting and editing elements can help you create a clean mesh topology.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "PolyGroups are a set of grouped triangles that help your modeling workflow. For example, you can construct quad-like groups for box modeling. To learn more about PolyGroups and how they differ from triangles, see <a data-document-id=\"3224104\" href=\"https://dev.epicgames.com/documentation/unreal-engine/understanding-polygroups-in-unreal-engine?application_version=5.8\">Understanding PolyGroups</a>.",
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

## Accessing the Toolbar

The Mesh Element Selection toolbar is enabled by default in Modeling Mode. For more information about Modeling Mode and how to access it, see [Modeling Mode Overview](https://dev.epicgames.com/documentation/unreal-engine/modeling-mode-in-unreal-engine?application_version=5.8).

To toggle the toolbar, follow these steps:

1. In **Modeling Mode Quick Settings**, click the **gear** icon.
2. Click **Mesh Element Selection**.
3. Exit and re-enter Modeling Mode.

The toolbar should appear in the **Viewport**. Additionally, when you re-enter Modeling Mode, the **Select** category becomes available with tools for editing your element selections.

## Using Mesh Element Selection

You can transform element selections with the modeling gizmo and use the **Select** category tools for additional edits. When you open an available tool, your selected elements are carried over.

The element selection is not editable when you open a tool. To update the selected elements, you must exit the tool, adjust the selection, and then re-enter the tool.

Selection commands, such as **Select All** and **Invert Selection**, help you quickly select your desired elements. You can adjust the method for highlighting elements by toggling **Drag Mode**. The Drag Mode options are clicking individual elements or dragging to select multiple elements with your mouse. To learn more about these properties, see the **Toolbar Properties** section on this page.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The mesh element selection is locked by default for imported static meshes and volumes. This setting ensures you don't accidentally edit the mesh's geometry. To enable element selection, you can toggle the <strong>lock</strong> icon in the toolbar.",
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

### Gizmo and Numerical Control

You can transform each element selection with the modeling gizmo or use the **Transformation** panel for numerical input. To adjust the gizmo's orientation from local space to normal selection, use the additional settings section of the toolbar (see the table below).

To learn more about the modeling gizmo and Transformation panel, see the [Gizmo](https://dev.epicgames.com/documentation/unreal-engine/modeling-mode-in-unreal-engine?application_version=5.8) section of the Modeling Mode overview.

### Toolbar Properties

| Icon | Description |
| --- | --- |
| ![Element Selection](https://dev.epicgames.com/community/api/documentation/image/7e97b057-9865-4b3d-bec6-28152456d6ae) | Disable element selection. Returns to mesh selection. |
| ![Triangles](https://dev.epicgames.com/community/api/documentation/image/fc4af25d-8b26-443b-83a4-6b22bb44f016) | Select triangles (faces). |
| ![Triangle Edges](https://dev.epicgames.com/community/api/documentation/image/1d7501bf-8304-47c7-b833-a248857d8e92) | Select triangle edges. |
| ![Triangle Vertices](https://dev.epicgames.com/community/api/documentation/image/da2d1f57-356e-4113-9e80-64fccc9fa82b) | Select triangle vertices. |
| ![PolyGroup](https://dev.epicgames.com/community/api/documentation/image/ef29f6e0-56b1-40ca-98e8-d5b6cf705b49) | Select PolyGroups (faces). |
| ![PolyGroup Edges](https://dev.epicgames.com/community/api/documentation/image/7a2754e8-46f1-4dbd-993f-3bfd4b3eb610) | Select PolyGroup edges, also known as borders. |
| ![PolyGroup Vertices](https://dev.epicgames.com/community/api/documentation/image/911f675e-c7f8-4566-9d16-38e73a41c23f) | Select PolyGroup vertices, also known as corners. |
| ![Additional Selection](https://dev.epicgames.com/community/api/documentation/image/cd8d2549-3381-46d2-804c-3c57032794b9) | Additional selection functionality: Select All Expand to Connected Invert Selection Invert Connected Expand Selection Contract Selection |
| ![Additional Settings](https://dev.epicgames.com/community/api/documentation/image/d5767c8f-e879-48d4-8e5e-71d14e2a4dcf) | Additional settings: **Drag Mode:** Method for mouse selection: **None:** Click individual elements **Path:** Click an element, then drag to highlight more **Selectable Mesh Types:** Volumes Static Meshes **Local Frame Mode:** Adjusts the gizmo's orientation: **From Geometry** (selection normal) **From Object** (local space) Selection Filters: Hit Back Faces Soft Selection: Radius Mode Lock Target |
| ![Lock](https://dev.epicgames.com/community/api/documentation/image/69459a7f-1464-4d3d-80b4-f6fb9d257b90) | Locks and unlocks the selected mesh from element selection. Available when you choose an element type. |

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "PolyGroup elements are based on the grouping of triangles. To obtain a specific selection, try adjusting your PolyGroups. To learn more, see <a data-document-id=\"3224104\" href=\"https://dev.epicgames.com/documentation/unreal-engine/understanding-polygroups-in-unreal-engine?application_version=5.8\">Understanding PolyGroups</a>.",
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

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can change how mesh element selections look in <b>Editor Preferences &gt; Plugins &gt; Mesh Element Selection</b>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<b>Point Size</b> and <b>Line Width</b> set the size of points and lines. Set either to 0 to hide them. <b>Occluded Brightness</b> sets how bright elements behind the mesh appear in wireframe view modes. You can also set the <b>Unselected</b>, <b>Selected</b>, <b>Hover Over Selected</b>, <b>Hover Over Unselected</b>, and <b>Soft Selected</b> colors.",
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

### HotKeys

| Command | Description |
| --- | --- |
| **Shift + Click (Mesh)** | Adds elements to selection. Use **Ctrl + Drag** when **Path Drag Mode** is enabled. |
| **Ctrl + Click (Mesh)** | Removes elements from selection. Use **Ctrl + Drag** when **Path Drag Mode** is enabled. |
| **Ctrl + Z** | Undo an action. |
| **Middle Mouse + Translate (Gizmo)** | Repositions the gizmo temporarily. |
| **Shift + Ctrl + Click (Gizmo)** | Repositions the gizmo grid to the hit normal. |
| **B** | Toggle **Soft Selection**. |

## Select Category Tools

Many of the tools in the **Select** category open a panel with additional operations. However, the **Clean** and **Delete** options are one-click operations.

- **Delete:** Removes the selection.
- **Clean:** Retriangulates the selection. Works on PolyGroup selections only.

You can find more information on the remaining tools in the table below.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Some tools are only available for specific elements or located in another category.",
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

| Tool | Description |
| --- | --- |
| **Extrude** | Protrudes geometry from the set of selected faces by moving and stitching them. |
| **Extrude Edges** | Protrudes geometry from the set of selected edges by moving and stitching them. |
| **Offset** | Protrudes selected faces similar to the Extrude operation, but defaults to moving faces along vertex normals instead of a single direction. Mouse movement controls the offset distance. Click in the viewport to complete the offset. |
| **PushPull** | Faces can cut away the mesh or bridge mesh parts. To learn more, see [Push Pull](https://dev.epicgames.com/documentation/unreal-engine/push-pull-tool-in-unreal-engine?application_version=5.8). |
| **Inset** | Insets the current set of selected faces. Mouse movement controls the inset distance. Click in the viewport to complete the inset. |
| **Outset** | Expands the set of selected faces out. Mouse movement controls the outset distance. Click in the viewport to confirm the outset distance. |
| **Cut** | Divides the selected PolyGroup faces at the drawn line, as if cutting them with a plane through that line. Click the face to draw the cutting line. New PolyGroups are formed at the border of the cut. |
| **Bevel** | Slants the edge loops around the selected faces. |
| **Insert Loops** | Adds a chain of edges across quads in a mesh. You can not insert edges on non-quad faces. |
| **Weld** | Merges the selected element to its matching disconnected element within a distance tolerance. The tool is available in the **Mesh** category. |
| **Split** | Disconnects the elements you select from the non-selected elements to create a second mesh. The tool is available in the **XForm** category. |
| **Smooth** | Softens the edges of surfaces by moving vertices towards the averaged location of their neighbors. Available in the **Deform** category. To learn more, see [Smooth](https://dev.epicgames.com/documentation/unreal-engine/smooth-tool-in-unreal-engine?application_version=5.8). |
| **Lattice** | Edits a mesh's vertices through a 3D grid of points. The tool is available in the **Deform** category. To learn more, see [Lattice](https://dev.epicgames.com/documentation/unreal-engine/lattice-tool-in-unreal-engine?application_version=5.8). |
| **Displace** | Adds tessellation and distortion to a mesh. The tool is available in the **Deform** category and when using the **Flat** subdivsion type. To learn more, see [Displace](https://dev.epicgames.com/documentation/unreal-engine/displace-tool-in-unreal-engine?application_version=5.8). |
