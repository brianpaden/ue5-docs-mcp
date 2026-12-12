# Accessing Mesh Terrain

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/accessing-mesh-terrain-in-unreal-engine

> Application Version: 5.8

### Enable Mesh Partition Plugins

To use Mesh Terrain you must enable these plugins:

| **MeshPartition** | Enables the Mesh Partition system core functionalities. |
| --- | --- |
| **MeshPartitionWater** | Enables waterbody tools to translate to the Mesh Partition system. |
| **PCG MeshPartition Interop** | Extra plugin for the Procedural Content Generation (PCG) framework interacting with the Mesh Partition system. |
| **Mesh Terrain Mode** | Enables the Mesh Terrain Mode toolbar. |

![Select Plugins in the Edit menu](https://dev.epicgames.com/community/api/documentation/image/19760a8a-0d61-4922-a1dd-26013bf95ece)

![Mesh Terrain plugins](https://dev.epicgames.com/community/api/documentation/image/fc4e726e-58db-4f25-9f17-4c2e4030383c)

### Mesh Terrain Mode

After you enable the plugins, the **Mesh Terrain mode** is available in the editor.

![Select Mesh Terrain mode](https://dev.epicgames.com/community/api/documentation/image/b4f367a2-a931-4bbd-bf8e-eeedadaca7e0)

The Mesh Terrain mode toolbar has 6 tabs:

| **Create** | ![Mesh Terrain mode Create tab](https://dev.epicgames.com/community/api/documentation/image/e84093ab-2cc0-428b-89d9-1ec16b3668ac) | The create tab is your starting point to create your base mesh partition actor. |
| --- | --- | --- |
| **Edit** | ![Mesh Terrain mode Edit tab](https://dev.epicgames.com/community/api/documentation/image/71608662-8a6f-43b8-a403-555823f6331b) | Edit base sections of an existing mesh partition or convert regular static mesh in the level into mesh partition geometry. |
| **Modifiers** | ![Mesh Terrain mode Modifiers tab](https://dev.epicgames.com/community/api/documentation/image/2b3e2ce9-9e3d-4240-a7ae-da189e0d4bbb) | All mesh terrain modifiers are accessible here. Drag and drop any of them onto your terrain. |
| **Sculpt** | ![Mesh Terrain mode Sculpt tab](https://dev.epicgames.com/community/api/documentation/image/60351e51-70f1-4038-b41a-0bff783fc5ea) | Access available brushes for modifiers with sculpting capabilities. You need to first select a modifier. |
| **Paint** | ![Mesh Terrain mode Paint tab](https://dev.epicgames.com/community/api/documentation/image/49d2a87f-57c9-456a-92eb-fc8524cbec6e) | This enables paint mode for modifiers that have painting capabilities. You need to first select a modifier. |
| **Shapes** | ![Mesh Terrain mode Shapes tab](https://dev.epicgames.com/community/api/documentation/image/e8b1df09-25bf-437d-9565-e7262407ff0b) | Add common primitive shapes to your level which you can then convert into mesh partitions. |

### Mesh Partition Outliner

The **Mesh Partition Outliner** provides you with a consolidated view of all the modifiers, priorities, visibility, and other useful information. The modifiers are shown in build order from the bottom. Modifiers are shown in their appropriate layer.

In addition, the modifiers show a count that reflects the time to calculate the modifier. This is useful for diagnosing which modifiers have the biggest impact on processing time.

Next to the time is the "Build To" slider bar. You can slide the bar up or down to control how much of the layer stack gets built. This can be useful when you are working on a layer and you want to hide any other modifiers on top for quicker iterations.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Selecting a modifier from this panel selects the modifier component and not the root of the parent actor.",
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

![Mesh Partition Settings in the Tools menu](https://dev.epicgames.com/community/api/documentation/image/d079983b-c98f-4286-a75c-c516bd302b49)

_Open the Mesh Partition Outliner from the UE main menu, under Tools > Mesh Partition Settings._

![Modifiers in the Mesh Partition Outliner](https://dev.epicgames.com/community/api/documentation/image/40dd6076-8ecb-4cae-860a-2a38ff9cb46a)

_Mesh Partition Outliner_
