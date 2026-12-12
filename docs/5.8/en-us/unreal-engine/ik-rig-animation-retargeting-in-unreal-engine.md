# IK Rig Retargeting

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine

> Application Version: 5.8

You can use **IK Rigs** to create animation retargeting between different **skeletal meshes**. This differs from Unreal Engine's traditional [Animation Retargeting](https://dev.epicgames.com/documentation/unreal-engine/animation-retargeting-in-unreal-engine?application_version=5.8) feature in that you can transfer animation between skeletons with varying numbers of bones, bone names, and orientations, while optionally maintaining precise hand or foot contact points using IK.

Retargeting animations provide a way to share animation data between multiple different skeletons, without needing to create and manage new animations outside of UE.

This page provides an overview of the **Retarget Editor**.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For information about using UE’s automatic retargeting tools, see the <a data-document-id=\"3231049\" href=\"https://dev.epicgames.com/documentation/unreal-engine/auto-retargeting-in-unreal-engine?application_version=5.8\">Retarget Editor</a> documentation.",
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

### Prerequisites

- Your project has two different skeletal meshes to evaluate the retargeting process.
- You already created IK Rig assets and defined retargeting chains within them. Refer to the [Retargeting Bipeds with IK Rig](https://dev.epicgames.com/documentation/unreal-engine/retargeting-bipeds-with-ik-rig-in-unreal-engine?application_version=5.8) page for how to do this.

## Creation and Overview

To create a retarget asset, click **Add (+)** in the Content Browser, then select **Animation > IK Rig > IK Retargeter**. A dialog window appears where you must select the IK rig that you want to retarget animation from. Once selected, name and open the **Retarget asset**.

![An example of creating a retargert asset with the IK Retargeter.](https://dev.epicgames.com/community/api/documentation/image/bc0f0d27-84e1-460f-a959-fd922664d119)

The retarget editor contains the following tools and options:

![An example of the retarget editor with callouts for all the panels and tools.](https://dev.epicgames.com/community/api/documentation/image/6137f835-3ef4-44b8-819d-b78fc544f4f0)

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <b>Play</b> button is now on the toolbar, click <b>Run Retarget</b> to play the retargeted animation.",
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

1. **Toolbar**: Here you can save changes, browse associated assets, and more. **Run Retarget** and **Show Retarget Pose**: Provides a way to edit, save, and import the base retarget poses on either the source or target character. **Asset Settings**: Shows the different settings for the Asset and other various display options such as Preview Mesh, Mesh Offsets, Op Stack Execution, and more. **Override Sets**: Button to open the Override Sets panel. **Variables**: Button to open the Variables panel.
2. **Op Stack** and **Hierarchy** panel: **[Op Stack](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.8#retargeting-stack-framework)**: The retarget editor reads the order of operations from the top down to construct the retarget. **[Hierarchy](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.8#hierarchy-display)**: A list of character bones appears. Select a character and filter bones and their assigned chains from the list of bones.
3. **Asset Browser** and **Variables** panel: **[Asset Browser](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.8#preview-animation-and-export)**: Select the animations from the source to preview in the editor and export the selected animations. **[Variables](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.8#variables)**: Add variables to the list and create custom Retarget Pose From Mesh AnimNodes for the retarget asset.
4. **Retarget Output Log**: Displays debug information, warnings, and errors indicating the current status of your retarget editor.
5. **Details**, **Preview Settings**, and **Override Sets** panel: **Details**: A list of settings appear in the panel when an operation or a bone is selected. **Preview Settings**: Different previews of the retargeted animations appear in the editor and the viewport. **[Override Sets](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.8#override-sets)**: When an override is selected, you can override specific retarget operation (op) property values, and enable or disable individual operations.
6. **Viewport**: Here you can preview and debug the source, and target characters being retargeted.

## Retarget Chains

Limbs and other appendages you want to transfer in the retarget process must be defined on both the source and target IK rigs. This is a process similar to "characterizing" your rig as seen in other applications like Autodesk MotionBuilder or Maya. The main difference is you define it by joint chains, rather than by individual bones. This provides flexibility in retargeting characters with vastly different bone structures.

For example, if your target character contains more arm joints than your source, the retargeting behavior still works correctly because you are defining the entire arm chain, no matter the number of bones.

![retarget chains example](https://dev.epicgames.com/community/api/documentation/image/8ba3f9fd-6e24-423b-8d22-575516f48508)

1. Source arm chain.
2. Target arm chain.

### Chain Creation

Retargeting chains are automatically created from the [IK Rig Editor](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8)  toolbar by clicking **Auto Create Retarget Chains**. To create a chain, open the IK Rig asset for both characters, navigate to the IK Retargeting panel, then do the following:

1. Click **Add New Chain (+)**. ![Select Add New chain from the IK Retargeting panel to add a new chain to your target character](https://dev.epicgames.com/community/api/documentation/image/a7a161f3-1f87-401a-bd13-77efa4cfa11f)
2. In the **Add New Retarget Chain** dialog window, ensure **Chain Name** is set correctly, then click **Add Chain**. In most cases, the IK rig automatically assigns this value from its list of [common chain names](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.8#chain-properties-and-names). ![Provide a new name for the Chain Name then select Add Chain.](https://dev.epicgames.com/community/api/documentation/image/6855b690-da34-454f-a653-06a4a8b1c58b)

You can also create chains by selecting every bone in the intended chain, right-clicking on them in the **Hierarchy** panel, and selecting **New Retarget Chain…**

![Create a new chain from the Hierarchy panel by right-clicking to open the hierarchy dropdown menu and selecting New Retarget Chain...](https://dev.epicgames.com/community/api/documentation/image/c41dc375-d4ee-42d6-9cd8-140d7b4e94cf)

_New Retarget Chain..._

### Chain Properties and Names

Chains require the following parameters to be set:

| Name | Description |
| --- | --- |
| **Chain Name** | The name of this chain. This name can be arbitrary, but it should match with the intended retarget chain in the other IK rig. |
| **Start Bone** | The starting Bone of the retarget chain. If you are retargeting an arm, then typically you would select the upper arm bone here. |
| **End Bone** | The ending Bone of the retarget chain. If you are retargeting an arm, then typically you would select the hand bone here. |
| **IK Goal** | You can optionally select an [IK Goal](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8#ik-goals) here in order to stabilize limbs or chains which may not be retargeting with good accuracy. This means you also need to create [Solvers](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-solvers-in-unreal-engine?application_version=5.8) for those goals, which executes their solve after the retargeting process. |

The **Chain Name** property automatically fills in itself depending on the name of the selected bones used when creating the chain. The system looks for common bone names used, and then picks a name that best matches the selected bones. This mapping list is as follows:

| Chain Name Mapping | Bone Names to Search For |
| --- | --- |
| **Head** | `head` |
| **Neck** | `neck` |
| **Leg** | `leg` `hip` `thigh` `calf` `knee` `foot` `ankle` `toe` |
| **Arm** | `arm` `clavicle` `shoulder` `elbow` `wrist` `hand` |
| **Spine** | `spine` |
| **Jaw** | `jaw` |
| **Tail** | `tail` `tentacle` |
| **Thumb** | `thumb` |
| **Index** | `index` |
| **Middle** | `middle` |
| **Ring** | `ring` |
| **Pinky** | `pinky` |
| **Root** | `root` |

For symmetrical chains, such as arms and legs, the auto-naming feature is determined by comparing the average location of the bones in the chain, and then assigning a prefix of **Left** or **Right**. If the selected bones are mostly located on the negative X side, they are "Left", positive X is "Right", and if they are relatively centered on the X axis, then they are considered "Center" and no prefix is applied.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If multiple chains are created for bones with similar names, a numerical suffix will apply for each subsequent chain. For example, if you were retargeting a creature with multiple heads, then the resulting chains would read as <strong>Head_1</strong>, <strong>Head_2</strong>, and <strong>Head_3</strong>. You can manually name your chains however you like, but this convention is helpful to establish standard naming conventions and retarget quickly using other IK Rigs.",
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

### Pelvis

In addition to defining chains, you must also define the **pelvis** bone. This is done so the character's root motion can be defined and transferred in a proportional way.

Like chains, the pelvis is defined in the IK Rig Editor. To do this, open the **IK Rig asset** for both characters, navigate to the **Hierarchy** panel, right-click the bone and select **Set Pelvis**.

![Right-click on the Pelvis bone in the HIerarchy panel and select Set Pelvis from the dropdown menu.](https://dev.epicgames.com/community/api/documentation/image/55510ca0-b86d-473a-8bbd-fd97ce53106d)

_Set Pelvis_

Once done, the pelvis indicates with the selected bone in the **Hierarchy** and the **IK Retargeting** panels.

![pelvis indication](https://dev.epicgames.com/community/api/documentation/image/43818e2f-b217-4b57-890a-5b4b95c952d4)

## Retargeting Stack Framework

The retarget stack framework is a collection of modular operations which are evaluated on a bone chain selected from the bone hierarchy. The retargeting operations are a more performant way to edit skeletal meshes and retarget animations.

![Retargeting Operation Stack](https://dev.epicgames.com/community/api/documentation/image/7e2e9caa-816e-4811-8109-20a4a1285236)

You add custom operations for the retargeter by selecting and arranging only the operations necessary for a select bone chain to retarget a pose or animation. Each operation can be reordered within the stack.

Some operations have a sub-stack of operations for custom logic and evaluations that need to be applied in a certain order or method to expand an existing operation.

All retargeting operations support setting custom LOD thresholds. Custom LOD thresholds are set per-operation, this provides a way to skip costly steps automatically at higher LODs. Some operations have debugging capabilities in their settings.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can create your own ops using C++.",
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

Visit the **[Retarget Operation Stack](https://dev.epicgames.com/documentation/unreal-engine/retargeting-operation-stack-in-unreal-engine?application_version=5.7)** page to learn more about the retargeting operation stack and the individual operations.

## Retarget Pose

Depending on the reference poses of the characters being retargeted, you might need to edit this pose in the form of a base Retarget Pose. Typically you need to do this if your target character's reference pose is different from the source, such as being in a T-pose, rather than an A-pose. Matching these retarget poses increases the accuracy of the retargeting.

![retarget pose comparison](https://dev.epicgames.com/community/api/documentation/image/a21c9886-1ed5-4f7b-9414-25d8196e0972)

1. Source character's reference pose is an A-Pose.
2. Target character's reference pose is a T-Pose.

You can resolve reference pose discrepancies by toggling to **Editing Retarget Pose** in the toolbar, then edit, import, or export different poses using the **Retarget Pose** tools in the **Hierarchy** panel.

```json
{
  "type": "comparison_slider",
  "image_left_id": 26961119,
  "caption_left": "Running Retarget",
  "image_right_id": 26961120,
  "caption_right": "Editing Retarget Pose",
  "image_left": {
    "id": 26961119,
    "file_name": "Running Retarget.png",
    "file_size": 339508,
    "content_type": "image/png",
    "created_at": "2026-06-19T19:47:41.779+00:00",
    "height": 540,
    "width": 1037,
    "storage_key": "3f68fb69-5fcf-4baa-845b-732fb585cdf9",
    "context": "documentation"
  },
  "image_right": {
    "id": 26961120,
    "file_name": "Editing Retarget Pose.png",
    "file_size": 357321,
    "content_type": "image/png",
    "created_at": "2026-06-19T19:47:41.933+00:00",
    "height": 540,
    "width": 1037,
    "storage_key": "c9c1a2d1-4073-4e89-b7f1-0989ff081eb8",
    "context": "documentation"
  },
  "image_left_storage_key": "3f68fb69-5fcf-4baa-845b-732fb585cdf9",
  "image_right_storage_key": "c9c1a2d1-4073-4e89-b7f1-0989ff081eb8",
  "context": "documentation",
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
      "content": "Clicking <b>Source</b> or <b>Target</b> changes the focus of the Retarget Pose tools and Hierarchy panel to either the source or target character.",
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

### Create and Edit Pose

Although you can edit the **Default Pose** for any of your retargeted characters, we recommend creating new retarget poses if you need to make adjustments. To do this, click **Create (+) > Create**, name the new retarget pose, then click **Ok**.

![create new retarget pose](https://dev.epicgames.com/community/api/documentation/image/33d8589d-54a5-4d34-aa7b-d6f808c148cb)

Next, ensure **Current Retarget Pose** is set to your new pose, then **enable Edit Mode**. You can now select and modify bones in the viewport and match the poses. When finished, **disable** Edit Mode.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For extra precision, you can numerically modify retarget poses in the <strong>Details </strong>panel where a rotation value of 0, 0, 0 returns the bone to its reference pose.",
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

### Importing and Exporting Poses

Rather than manually creating new retarget poses, you can also import them from [Animation Sequences](https://dev.epicgames.com/documentation/unreal-engine/animation-sequences-in-unreal-engine?application_version=5.8) or [Pose Assets](https://dev.epicgames.com/documentation/unreal-engine/animation-pose-assets-in-unreal-engine?application_version=5.8).

To import from an **Animation Sequence**, click **Create (+) > Import from Animation Sequence**. In the dialog window, select the sequence to import from and set the following parameters:

- **Sequence Frame** defines a specific frame of the animation sequence to base the imported pose on. By default this will be set to **0**, which will use the first frame of the animation.
- **Pose Name** defines the name of the Retarget Pose upon importing.

![import pose from animation](https://dev.epicgames.com/community/api/documentation/image/9c9e618a-615f-4076-a38e-cb4891eafe86)

To import from a **Pose Asset**, click **Create (+) > Import from Pose Asset**. In the dialog window, select the pose to import from, click the dropdown menu to set the specific pose name to use, then select **Import Retarget Pose**.

![import pose from pose asset](https://dev.epicgames.com/community/api/documentation/image/cc09ed7a-ea7c-427e-878d-00e34e7a9c5c)

You can also export retarget poses as a **Pose asset** to share with other IK Retargeting assets in your project. To do this, click **Create (+) > Export Pose Asset**, give your asset a name, then click **Save**.

![export pose asset](https://dev.epicgames.com/community/api/documentation/image/22724463-5451-478a-84cb-c8cbb8b5f85d)

### Miscellaneous Workflows

The Retarget Pose area also contains the following miscellaneous tools to assist with creating and editing your Retarget Pose:

| Name | Description |
| --- | --- |
| **Current Retarget Pose** | Displays the current Retarget Pose used by either the Source or Target character. Initially this will only list **Default Pose**, and populates when you create new poses. You can click the dropdown menu to select different poses. ![Image](https://dev.epicgames.com/community/api/documentation/image/663d6b2b-1c76-43aa-b691-1bbafbdbf1f1) |
| **Running Retargeter / Edit Retarget Pose** | When enabled, this engages the retargeter so you can preview the results of the current retarget pose using animation sequences. Disabling this switches back to Edit Retarget Pose mode, where you can continue to make further refinements if necessary. [Video: V_pj15qG](https://dev.epicgames.com/community/api/cms/videos/V_pj15qG/embed.html) |
| **Retarget Pose Blend** | When making several edits to a retarget pose, it may be helpful to preview what changes have occurred on which bones. To help this, you can edit the Retarget Pose Blend slider. Setting it to **0** changes the pose back to the Skeletal Meshes default reference pose. Setting it to **1** changes the pose to the current Retarget Pose. [Video: V_DO66zC](https://dev.epicgames.com/community/api/cms/videos/V_DO66zC/embed.html) |
| **Reset** | You can use the **Reset** menu to reset the retarget pose back to the skeletal meshes default reference pose. You can select the following options: **Reset Selected Bones** resets only the bones you have selected in the viewport or Hierarchy. **Reset Selected and Children Bones** resets only the bones you have selected and their children in the viewport or Hierarchy. **Reset All** resets all bones. ![Image](https://dev.epicgames.com/community/api/documentation/image/915c3de3-7970-49fc-8ad7-a80da83d5f41) |
| **Auto Align** | Automatically aligns bones on the source skeleton to target, or aligns the bones of the target skeleton to the source. You can select the following options: **Align All Bones** resets the retarget pose and then auto aligns all retargeted bones using the specified method. **Align Selected** aligns selected bones using the specified method. **Align Selected and Children** auto aligns select bones and their children (recursive) using the specified method. **Alignment Method** aligns bones based on the selected method: **Direction** aligns the direction of the bone to match that of the equivalent bone in the other skeleton. Uses the chain hierarchy to define a direction vector. **Local Rotation Axes** aligns the local axes of the bone to match those of the equivalent bone in the other skeleton. May produce nonsensical results on skeletons with different rotation directions. **Global Rotation Axes** aligns the global axes of the bone to match those of the equivalent bone in the other skeleton. May produce nonsensical results on skeletons with different rotation directions. **Mesh** generates a direction vector for the bone based on the principal axis of the vertices weighted to the bone. **Snap Character to Ground** translates the whole skeleton vertically to restore original height from the ground. Uses the selected bone as the reference point for a grounded limb. Otherwise searches the bone for the lowest retargeted bone. |
| **Duplicate** | You can duplicate the current retarget pose by clicking **Create (+)** > **Duplicate Current**, then naming the new pose. |
| **Rename** | Rename the current retarget pose by clicking **Rename**, entering a new name, then clicking **Ok**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b946ffd8-fbb5-4dd1-a7e2-405e7e28415e) |

## Hierarchy Display

The **Hierarchy** panel displays the skeletal hierarchy of either the source or target character, depending on which is enabled. Bone names indicate if they are used in [Retarget Chains](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.5#retarget-chains) by highlighting in addition to the retarget chain column displaying the name of the chain being used.

![hierarchy panel](https://dev.epicgames.com/community/api/documentation/image/1076a954-a4c9-4a32-b455-555ba0612e31)

You can search to locate and filter specific bone names or retarget chains.

![hierarchy search](https://dev.epicgames.com/community/api/documentation/image/4a9f5279-c923-40bc-9c0b-6424f6153242)

You can also click the filter dropdown menu to set the following filters:

- **Hide Bones Not in a Chain**: Hides bones not used within a chain, regardless if the retarget editor is using the chain.
- **Hide Bones Not Retargeted**: Hides all bones not used by the retarget editor.
- **Hide Retargeted Bones**: Hides bones used by the retarget editor.

![hierarchy filter](https://dev.epicgames.com/community/api/documentation/image/a1fc0e28-6bed-438b-836b-50729647c168)

## Preview Animation and Export

The **Asset Browser** panel is used to preview and export the retargeting effect on different assets. Double-click an asset to play it.

[Video: V_JfA7un](https://dev.epicgames.com/community/api/cms/videos/V_JfA7un/embed.html)

Once you are satisfied with your retargeting results on the target character, you can export the animations to compatible [Animation Sequences](https://dev.epicgames.com/documentation/unreal-engine/animation-sequences-in-unreal-engine?application_version=5.8) for that character's Skeleton. To do this, select the animations you want to export in the **Asset Browser** panel, then click **Export Selected Animations**.

![export selected animations](https://dev.epicgames.com/community/api/documentation/image/d7d1ee45-1cee-4861-81b6-9128f715f1a6)

In the export dialog window, choose the export folder, then optionally specify the following rename properties:

- **Add Prefix**, which adds text before the new asset name.
- **Add Suffix**, which adds text after the new asset name.
- **Search for** and **Replace with**, which searches for existing names in the file name and replaces it with the name specified. Search and replace is not case sensitive.

Click **Export** to save your retargeted Animation Sequences.

![export retargeted animations](https://dev.epicgames.com/community/api/documentation/image/bf510609-542d-4fba-ba47-e19d0680d540)

## Retargeter Properties and Settings

### Asset Settings

The runtime for each operation is visible in the Details panel when the **Asset Settings** button is pressed and **Profile Ops** is enabled from the Details panel.

![Asset Settings](https://dev.epicgames.com/community/api/documentation/image/fac22df4-1e32-41c4-bc08-163efb25b936)

| Name | Description |
| --- | --- |
| **Source IKRig Asset** | The source IK rig to copy animation from. |
| **Source Preview Mesh** | The source skeletal mesh. You can change this, and the IK retargeting system will use name matching to attempt to make the IK rig compatible with a different mesh and skeleton. |
| **Target IKRig Asset** | The target IK rig to copy animation to. |
| **Target Preview Mesh** | The target skeletal mesh. You can change this, and the IK retargeting system will use name matching to attempt to adapt the IK rig to the provided skeleton and proportions. Incompatibilities are printed as warnings or errors in the **retarget output log**. |
| **Target Mesh Offset** | A positional offset that can be applied to the target skeletal mesh to offset it from the source. This is useful to help with previewing both characters, or if the target character is very large, requiring a larger offset. [Video: V_hSA07H](https://dev.epicgames.com/community/api/cms/videos/V_hSA07H/embed.html) |
| **Target Mesh Scale** | A preview scale modifier which you can use to increase or decrease the target character's scale. This is useful if your target is very small or large relative to the source, where changing this value can align their sizes more closely for convenience. ![Image](https://dev.epicgames.com/community/api/documentation/image/c6d6f876-9a9b-4e32-a9ab-fae401cb1180) |
| **Source Mesh Offset** | Similar to **Target Mesh Offset**, this is a positional offset you can apply to the source Skeletal Mesh to offset it from the target. |
| **Show Source Mesh** | Show or hide the source skeleton mesh in the editor viewport. |
| **Show Target Mesh** | Show or hide the target skeleton mesh in the editor viewport. |
| **Show Source Skeleton** | Show or hide the source skeleton in the editor viewport. |
| **Show Target Skeleton** | Show or hide the target skeleton in the editor viewport. |
| **Override Source Skeleton Color** | Override the source skeleton color in the editor viewport. |
| **Source Override Color** | Select a new skeleton color. |
| **Override Target Skeleton Color** | Override the target skeleton color in the editor viewport. |
| **Target Override Color** | Select a new skeleton color. |
| **Ignore Root Lock in Preview** | When set to true, animation sequences with **Force Root Lock** enabled act as though the setting is disabled. This affects only the preview in the retarget editor. Use ExportRootLockMode to control exported animation behavior. This setting has no effect on runtime retargeting where root motion is copied from the source. |
| **Debug Draw** | Provides a way to target chains. Tools are individualized by operation and controlled through the op stack. ![Image](https://dev.epicgames.com/community/api/documentation/image/e21fcd28-a919-4a98-89f0-75475fd569f8) |
| **Profile Ops** | Toggle performance profiling of the op stack. |

## Override Sets

**Override Sets** provides a runtime-configurable system for defining state-driven variations of retargeting behavior within a single retarget asset. You can efficiently manage production characters with override sets to apply retargeting behaviors for animations with different chain settings using the same retargeter, instead of manually swapping property values at runtime, or accepting a single configuration that doesn’t scale with your project.

![Image](https://dev.epicgames.com/community/api/documentation/image/783cbad9-e012-4d45-8613-33bebe33a8c4)

With Override Sets you can:

- Create, name, and manage Retarget Override Sets directly within the retarget editor.
- Create and switch between override sets during authoring.
- Change the active state of any override.

### Retarget Override Sets

Each override set can:

- Override specific retarget operation (op) property values, and enable or disable individual operations.
- Assign a different retarget pose using the new Override Retarget Pose op.Switch between Override Sets during authoring with variables to bind anim curves to retarget properties for animation-driven dynamic control.

![An example of overrides available from the Override Sets panel. The overrides will be used on the Offset Goals operation.](https://dev.epicgames.com/community/api/documentation/image/c3593546-1f87-4c7a-8988-8ecbfe49dff0)

Override sets are assigned at runtime via the Retarget Pose From Mesh AnimNode and UAF functions, supporting both blueprint and code-driven workflows. Blueprint-like variables can be declared in the editor, exposed as input pins on the Retarget Pose From Mesh node, and connected to op properties within an override set — facilitating gameplay states such as IsHoldingWeapon or IsEmote to drive retargeting behavior without additional blueprint wiring outside the asset.

Override sets duplication via the context menu speeds up authoring of similar variants. Default override sets can be defined to establish baseline configurations. Override set creation and management is also supported via Python and blueprints for pipeline and automation use cases.

### Overriding Op Properties

Any property within an op is overridable within an override set. To override an op, do the following:

- Specify which op properties to override, then apply the override values on top of the base retarget asset configuration when the set is active.

- Select an override set in the Override Sets tab and right-click on any op in the Op Stack.

You can add the properties of any op to an override set. There are additional actions to add either all properties or all change properties.

You can turn individual ops on and off in the Op Stack through an override set, toggling entire retargeting behaviors without modifying the base configuration. Override sets can have children; if the child is enabled, then the parent’s overrides come with it.

![An example of overriding a set using an operation.](https://dev.epicgames.com/community/api/documentation/image/c3b45da2-1c5a-4b3d-abc5-d6175ae4437b)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more information, see <b><a data-anchor-id=\"23881\" data-document-id=\"4787969\" href=\"https://dev.epicgames.com/documentation/unreal-engine/retargeting-operation-stack-in-unreal-engine-5-8?application_version=5.8#retarget-pose\">Retarget Pose Op</a></b>.",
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

### Export Overrides

You can use override sets to specify a list of settings for offline retargeting as well. Within the retarget editor, activate the override sets that are desired and then export. For batch retargeting, use an existing retargeter and not an auto-generated retargeter, then select the override to apply from the **Override Set to Apply** drop-down menu.

![An example of applying an override set to a retarget asset.](https://dev.epicgames.com/community/api/documentation/image/494fb844-8ee1-4e4b-bf25-9df4d842cc75)

### Scripting Override Sets

Scripting override sets means you can create and configure retarget override sets with Python scripting to facilitate pipeline tooling, batch setup, and automated override authoring workflows. In the retarget editor, specify that you're using custom override sets and then supply the name of the override on the node. This replaces the former workflow of Retarget Profiles.

## Variables

Use Variables to create and switch between Override Sets during authoring.

![Image](https://dev.epicgames.com/community/api/documentation/image/a5294c63-824d-4200-8caf-df642ea309ab)

Declared variables are exposed as input pins on the Retarget Pose From Mesh AnimNode, enabling gameplay state values, such as IsHoldingWeapon, IsEmote, or locomotion-related inputs to be passed directly from the AnimBP/UAF into the retargeter at evaluation time. While variables can be bound within the blueprint node, the override set has to be active in order for the variable to apply to the bound property in the override set.

![An example of selectable variable pins.](https://dev.epicgames.com/community/api/documentation/image/425cea0b-b9ff-4864-b2a5-ec4df3590d58)

![An example of a Retarget Pose From Mesh node with two override sets.](https://dev.epicgames.com/community/api/documentation/image/d4d48668-b183-4e15-bc85-cd3083145a87)

### Override Set at Runtime

You can assign a Retarget Override Set on the Retarget Pose From Mesh AnimNode and UAF node to activate a configuration variant at the point of retargeting in the Animation Blueprint or Unreal Animation Framework. Specify the number of override sets in use by adding array elements to the Override Set to Apply array, then supply the name of the override on the node.

![An example of the Override Sets panel.](https://dev.epicgames.com/community/api/documentation/image/c4e44a5a-c0a4-4eba-a4e4-e680f48a4cc5)

![An example of the Retarget Pose From Mesh node with the override set applied to the Legup set.](https://dev.epicgames.com/community/api/documentation/image/b999739b-cfb7-4ae0-ad0b-2eb0edd42dd0)

You can declare single value Blueprint-like variables in the retarget editor and bind them to op properties within a Retarget Override Set.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You cannot use arrays, maps, or sets.",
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

![A single declared variable.](https://dev.epicgames.com/community/api/documentation/image/57b87847-e745-4595-b71b-cc1f30fdecde)

![An example of a bindable variable.](https://dev.epicgames.com/community/api/documentation/image/9cffa46b-211b-4796-b804-187280e5b8a8)

### Binding Anim Curves

You can bind an anim curve value from the running animation sequence to a specific retarget property within a **Retarget Override Set** similar to Variables. This provides a way for animation-authored curve data to dynamically control retargeting behavior at runtime. For example, blending between different chain configurations as a character transitions between states — without requiring blueprint or code changes.

![An example of binding an AnimCurve.](https://dev.epicgames.com/community/api/documentation/image/ab36ff26-0836-4e9b-b9ee-358d8c2a18a8)

![An example of AnimCurves changed using variables.](https://dev.epicgames.com/community/api/documentation/image/b0769810-92b7-4cf5-9507-647846c995ef)
