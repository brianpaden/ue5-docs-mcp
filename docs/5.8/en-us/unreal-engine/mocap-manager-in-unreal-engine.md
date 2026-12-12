# Mocap Manager

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mocap-manager-in-unreal-engine

> Application Version: 5.8

This tutorial provides a complete walkthrough of **Mocap Manager** (part of the Performance Capture Workflow Plugin) in Unreal Engine.

This tutorial covers the following topics:

- Enabling the plugin
- Setting up your mocap stage representation
- Managing performers, characters, and props
- Configuring Live Link
- Recording and reviewing takes
- Creating a custom workflow
- Using Metahumans with Mocap Manager

## Set up Mocap Manager

To open **Mocap** **Manager**, follow these steps:

1. In the main menu, click **Edit > Plugins**.
2. Search for and enable the **Performance Capture Workflow** plugin. When prompted, restart the editor.
3. In the main menu, click **Window > Virtual Production > Mocap Manager**. ![Image](https://dev.epicgames.com/community/api/documentation/image/86b38eee-d266-4c6c-b092-a5ecaab7962a)

### Create the Required Data Tables

Mocap Manager is a centralized location for controlling what is needed during a mocap shoot. It is designed to lead you through the process linearly, from start to finish.

There are two data tables to keep track of your shoots — a **Productions Table** and a **Sessions Table**.

Productions are intended as the highest level container; many sessions can be created in a production. Productions can be used to organize larger efforts (such as separate games or cinematic deliveries) in a single Unreal project. They are optional — you can use the default production instead.

Sessions are a collection of folders and assets for a given shoot. Sessions represent individual capture sessions, such as a morning or an afternoon shoot. When you create a session, folders and a collection of assets used during a session are created.

To create and assign these data tables, follow these steps:

1. In the Mocap Manager window, click **Create Missing Assets** if prompted. ![The Create Missing Assets button](https://dev.epicgames.com/community/api/documentation/image/639b7995-c545-4895-8606-05f9a5ed2a23)
2. Select **Yes** to create these assets in the default folder (`/Game/Pcap`) or select **No** to choose a custom location.

Once you have created the data tables, follow these steps:

1. In the main menu, click **Edit > Project Settings**.
2. In the **Project Settings** window, navigate to **Performance Capture**. Under **Internal Database Tables**, assign the Sessions and Productions data tables. ![Image](https://dev.epicgames.com/community/api/documentation/image/63e11f3a-4d9b-4c9c-8631-9ff5c63e0021)

## Use Mocap Manager

In this section, you'll step through each major section of the Mocap Manager UI and learn about what each feature does.

### Session

In the **Session** tab, you can create and manage a capture session and generate a folder structure that becomes the active context for your shoot.

To create a new session, follow these steps:

1. In the **Create New Session** section, enter a session name and any optional notes.
2. Click **+ Session**.

This creates a folder in your project and the session becomes active. This folder structure is created per session and is placed under the **PCapRoot** folder defined in your **DefaultSessionTemplate** asset.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Mocap Manager can only have one active session at a time.",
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

Navigate to your session folder at any time by clicking the **folder** icon in Mocap Manager, in the top-right of the UI.

![Jump to session folder button](https://dev.epicgames.com/community/api/documentation/image/5a1869d0-58ad-4d8d-8f5e-2f7f18ceca60)

Session templates allow for customization of folder structure and naming using dynamic [naming tokens](https://dev.epicgames.com/documentation/unreal-engine/BlueprintAPI/NamingTokens/GetNamingTokens?application_version=5.6).

![A session template data asset](https://dev.epicgames.com/community/api/documentation/image/8edd9d76-d80a-4217-bae6-fd05720be052)

All actors created by Mocap Manager are assigned to a data layer or sub-level for your session. Each session gets a new data layer or sub-level.

When you create a session, Mocap Manager checks if your open level is using **world partition** or **level streaming**. Depending on the context of creation, a data layer or sub-level is created in the `[SessionName]/Scenes` folder. This data layer or sub-level will be the edit context for your level. This means that all actors will be placed inside this context.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "It is not advised to change persistent level once you have created and started a session.",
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

### Stage

In the **Stage** tab, you can spawn, customize, and visually align a stage asset to match your physical mocap stage — giving you a spatial reference inside Unreal for where your real-world performers and cameras are.

The Performance Capture Workflow plugin comes with a default stage asset called **BP\_DemoStage** that you can duplicate and edit to suit your needs. This Blueprint spawns on any valid floor in front of the camera and is added to the Current Context for your level. For easier positioning when aligning your Unreal level to your real-world stage, you can toggle the grid view and the stage ghost meshes.

![An example mocap stage actor](https://dev.epicgames.com/community/api/documentation/image/aa14d097-2708-40f4-aab7-6c6d0a420a5a)

### Motion

In the **Motion**tab, you can create performers, characters, and props, and configure Live Link subjects.

#### Performers

In the **Performers** tab, you can create and spawn performers. Performers are encapsulated in a data asset called a **PCapPerformer**.

![The Performers tab](https://dev.epicgames.com/community/api/documentation/image/56a39975-1f73-44ce-9039-3c8d01a7d138)

To create a performer, follow these steps:

1. In the **Create Proportioned Mesh** section of the **Performers** tab, select a **Live Link Subject**from the dropdown menu. Only subjects with the role type **animation** (skeletal data) will be listed on the dropdown.
2. Click **Launch Workflow** to launch the **Create Proportioned Mesh** viewport. ![The Mocap Manager Proportioned Mesh workflow](https://dev.epicgames.com/community/api/documentation/image/287955e8-8bee-42e7-be8a-9ccda7c2ebf8)
3. In the viewport, align the skeleton over the origin (the pelvis at (0,0)) by asking the performer to move their position until they line up. Alternatively, expand the **Advanced** section and enable **Constrain** **Pelvis**. This locks the chosen pelvis bone above the mocap system’s origin, so the performer does not need to reposition themself.
4. Click **Create Mesh & IKRig**. This closes the **Proportioned Mesh** viewport and takes you back to the **Mocap Manager** panel.
5. Click **Create Performer** to generate the PCapPerformer data asset.

The performer will now be selectable from the **Spawn Performer** section. Click **Spawn** **Performer** and the newly created skeletal mesh with Live Link data applied will spawn, parented to your Stage Root actor.

#### Characters

In the **Characters** tab, you can create characters for your performers to control.

![The Character tab in Mocap Manager](https://dev.epicgames.com/community/api/documentation/image/e0aa1e00-c01f-47cc-80a9-b8039f7add44)

To create a character, follow these steps:

1. In the **Create New Character Asset** section, enter the following information: **Source Performer Asset**: Select the performer that will control this character. **Character Class**: Select the default **CaptureCharacter** class, unless you are using a custom Blueprint, such as the one from the Metahuman example above. Character Mesh: Assign the body skeletal mesh for the character. This is required for retargeting. **Character Name**: Enter a name for the character.
2. Click **Create Character Asset**. A character data asset is generated, storing references to the performer, retarget asset, IKRig, mesh, and CaptureCharacter class.
3. Click **Spawn Character** to spawn your character in the scene.

When you spawn your character, it will be attached to the Stage Root actor.

##### Tune Retarget

In this window, you can modify retarget properties on each bone chain. Retarget tuner is designed to work only with Humanoid Bipeds, as its chains are named specifically to match those created by auto IKRig scripts.

To open the Retarget Settings window, click the retarget tuner button on a character.

![The retarget tuner button, and the Retarget Settings window.](https://dev.epicgames.com/community/api/documentation/image/414e49af-20e9-4376-ad6c-acc8e5aa35f1)

#### Props

In **Props** tab, you can create props for your performers to use.

![The Props tab](https://dev.epicgames.com/community/api/documentation/image/9f362942-6e97-46c7-9329-c0734d24ad62)

To create a prop, follow these steps:

1. In the **Props** tab, click **Launch Workflow** to open the **Create Prop** viewport. ![Image](https://dev.epicgames.com/community/api/documentation/image/6f3f6bf8-b2c9-48d4-81a2-f0150626e998)
2. In either the **Static Mesh** or **Skeletal Mesh** dropdown menus, select a mesh for the prop.
3. In the **Subject** dropdown, select a Live Link subject.
4. In the Prop Offset section, make adjustments to align the mesh and the subject.
5. In the **Name Override** field, enter a name for the prop.
6. Click **Finalize**. This closes the **Create Prop** viewport and takes you back to the Mocap Manager panel.
7. Click **Create Prop Asset** to generate the PCapProp data asset.

You can spawn this prop into the level, same as the Performer data asset, by selecting it from the picker and clicking **Spawn Prop**.

##### Dynamic Prop Attachment

By default, props are created using the **DynamicPropComponent**. This is a Blueprint-defined actor component which you can customize by overriding the **Calculate Dynamic Offset** function. You are not required to customize it, as there is already logic to govern applying a dynamic offset to a single-handed prop.

Once you have spawned the prop into your level, click the **Prop Offset** button to open the prop tuning panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/17876859-50e3-4874-8947-67d3e6535bdb)

Here you can set the **CaptureCharacters** that will handle the prop, and which bones should be tested for hand contacts.

![Image](https://dev.epicgames.com/community/api/documentation/image/c90d8c1d-80a9-466a-a6fa-f4d3c581591b)

In the gif below, you can see the final result.

![Image](https://dev.epicgames.com/community/api/documentation/image/121b256a-879b-4dfd-b87c-09de88543c8e)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For best results, in your motion capture software, set the pivot of your tracked prop as close to the hand-contact region of the prop as possible.",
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

#### Live Link

In the **LiveLink** tab, you can toggle which of your incoming Live Link subject data is displayed in the preview. The icons in the list indicate the data type: skeletal mesh, camera, or markers.

You can choose to show individual subjects or all by clicking the **Show/Hide** icon.

![The LiveLink tab](https://dev.epicgames.com/community/api/documentation/image/efc991e6-0a6c-4d1b-aaf8-20e9fe07cf3c)

![Live Link data in the preview](https://dev.epicgames.com/community/api/documentation/image/5be82e2a-a525-488e-8893-409ce4282509)

### Record

In the **Record** tab, you can prep a slate to name your take, use the Mocap Recorder to select which actors and data to capture, and begin a recording.

#### Create Slates

You can predefine your recording names using slates with name and metadata. This also provides facility for a checklist to work through during a session.

To open the Slates tab in Mocap Manager, click the **Record** tab, then **Slates**.

![Image](https://dev.epicgames.com/community/api/documentation/image/bc5c6df4-9f3b-40a9-9db0-1ec7b63fc388)

Slates are stored in a data table. You can import updates using `.csv` files.

Click **Prep** on your chosen slate to use this name for your text recording.

#### Create a Recording

To record mocap in Mocap Manager, follow these steps:

1. Click the **Record** tab, then click **Mocap Recorder**. ![The Mocap Recorder tab](https://dev.epicgames.com/community/api/documentation/image/5df9c273-dbdf-4617-ac10-54c36d0bb84e)
2. Select which actors and data to capture (performers, props, Live Link, or audio).
3. Click **Record** to start recording. The rest of the interface locks down while recording.
4. Click **Stop** to stop recording.

Recordings are automatically logged into a Takes Data table.

### Review

In the **Review** tab, you can browse your Takes Data table, inspect the recording, assign star ratings for sorting and filtering, and export the table to `.csv` for production tracking.

To view your takes, follow these steps:

1. Click the **Review** tab, then click **Take View**. ![Image](https://dev.epicgames.com/community/api/documentation/image/40083938-da48-4649-a98a-8adb3538903a)
2. Under **Takes Data**, double-click a take to open it.

## Create a Custom Workflow

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The following tutorial assumes a working knowledge of Editor Utilities, Blueprint Namesspaces, UMG, MVVM and reparenting. ",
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

To create a custom workflow in Mocap Manager, you first need to create a data asset. This data asset contains an array of variables that define the name of a phase, a Texture2D to use as the icon, a bool to determine if this phase should be enabled and visible in Mocap Manager, and the Editor Utility Widget to display.

Alternatively, if you want to extend Mocap Manager you can simply duplicate and add additional entries to **DA\_MocapManagerDefaultWorkflow**, at the following location:

`/PerformanceCaptureWorkflow/Core/DA_MocapManagerDefaultWorkflow`

To create a custom data asset, follow these steps:

1. In the **Content** **Browser**, right-click and choose **Virtual Production > PCapDataAsset**. ![Image](https://dev.epicgames.com/community/api/documentation/image/97dca714-2ec7-4820-94d8-7183b0845fad)
2. In the **Pick Class** window, select the class **PCapWorfklowCustomization** and click **Select**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6d46487e-59a7-4c54-b8f7-bc493f509ad5)

This creates a new data asset of the type PCapWorkflowCustomization.

![Image](https://dev.epicgames.com/community/api/documentation/image/95a2aeb0-3929-423a-9424-e6759fe6b519)

To create an Editor Utility Widget, reparent it to the **EW\_PCapPanelBase** class, and update Project Settings, follow these steps:

1. In the Content Browser, right-click and choose **Blueprint > Editor Utility Widget**. ![Image](https://dev.epicgames.com/community/api/documentation/image/1b027ea8-caa1-48b2-b537-60e373a6c127)
2. In the new window, open the **Graph Editor** and select **Class Settings**. In the **Details Panel**, click the dropdown next to **Imported Namespaces** and select **PerformanceCapture**. ![Image](https://dev.epicgames.com/community/api/documentation/image/84cef86f-9924-49ea-9d5c-7cd9cf485259)
3. In the main menu, click **File > Reparent Blueprint**. ![Image](https://dev.epicgames.com/community/api/documentation/image/66203af8-15b9-4f5a-880e-707908a5ecad)
4. Search for and select **EW\_PCapPanelBase**. ![Image](https://dev.epicgames.com/community/api/documentation/image/31deef41-32ef-4350-88eb-06e002cfa1c6)
5. In the main menu, click **Edit > Project Settings**. Under **Performance** **Capture**, next to **Default** **Workflows**, assign your data asset. ![Image](https://dev.epicgames.com/community/api/documentation/image/7be30eb3-583a-424c-879c-76a2fd484320)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you use the same programming pattern as Mocap Manager, it is recommended you also subclass the <b>VM_PCapWokflow </b>view model class. You can do this by creating a new Editor Utility Blueprint and inherit from VM_PCapWorkflow.",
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
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <b>EW_PCapPanelBase </b>has custom events from OnActive and OnDeactivate that can be overridden to ensure the widget is up-to-date when it is made visible by the main Mocap Manager panel.",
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

## Prepare a Metahuman (Optional)

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "By default, Metahuman Blueprints are not ideal for mocap retargeting and recording because they do not use a SkeletalMeshComponent as their root component.",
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

On [Fab](https://www.fab.com/listings/c69db349-0046-445d-bd33-0477576979b9?lang=en), you can find a plugin to integrate MetaHumans with Mocap Manager with scripted action to convert a MetaHuman Blueprint actor to a CaptureCharacter Blueprint.

To manually prepare a Metahuman for the Mocap Manager, follow these steps:

1. Create a Blueprint derived from **CaptureCharacter**.
2. Copy the necessary skeletal mesh components and grooms from your Metahuman Blueprint into the new Blueprint.
3. Disable decals on all the components.
4. On all skeletal mesh components attached to the root, apart from the head, add a **Follow Leader Pose** node in the construction script to force these components to get their pose from the root component.
5. In the **Performance Capture** section of your Blueprint, untick **Force All Components to Follow Leader**.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If your character is not a Metahuman or does not use multiple meshes, you can directly use CaptureCharacter and assign a single skeletal mesh.",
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
