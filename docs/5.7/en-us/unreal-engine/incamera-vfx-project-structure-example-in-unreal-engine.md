# In-Camera VFX Project Structure Example

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/incamera-vfx-project-structure-example-in-unreal-engine

> Application Version: 5.8

The **In-Camera VFX Production Structure Example** is intended to provide a clean sample organizational structure for a Virtual Production project. You can duplicate this structure and modify it as necessary to meet the requirements of your own project. The structure described is based on the structure of the [In-Camera VFX Production Test](https://dev.epicgames.com/documentation/unreal-engine/incamera-vfx-production-test-sample-project-for-unreal-engine?application_version=5.8), expanded to cover additional common use cases.

### Content Browser Folders

Inside the **Content** folder of the **Content Browser**, create a folder named based on your Project Name, to hold any content specifically for your project. If required, create a folder named Common, which will contain any content that is shared with other projects.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Don't confuse the Project folder created by UE when the project was created (the root folder of the entire project) with the folder with your Project Name you create inside the Content Browser. We recommend varying the names so as not to confuse them.",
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

![Recommended project structure top level in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/b9da180d-de92-4db3-bab8-6215ef733ba3)

**Content/(Project Name)/[Assets](https://dev.epicgames.com/documentation/unreal-engine/assets-folder-structure-in-unreal-engine?application_version=5.8)**

All assets for creating Characters, Environments, and visual effects. Level Assets are not included here.

**Content/(Project Name)/[Envs](https://dev.epicgames.com/documentation/unreal-engine/envs-folder-structure-in-unreal-engine?application_version=5.8)**

Contains all levels, snapshots, and sublevels. Does not contain any Stage actors.

**Content/(Project Name)/[Media](https://dev.epicgames.com/documentation/unreal-engine/media-folder-structure-in-unreal-engine?application_version=5.8)**

Any media framework content such as EXRs and Movie Render Queue Outputs and Profiles.

**Content/(Project Name)/[Sequences](https://dev.epicgames.com/documentation/unreal-engine/sequences-folder-structure-in-unreal-engine?application_version=5.8)**

All level sequences, edits, animations, and related snapshots.

**Content/(Project Name)/[Stages](https://dev.epicgames.com/documentation/unreal-engine/stages-folder-structure?application_version=5.8)**

Stage-specific files like mocap layouts, green screen stages, and LED stages such as nDisplay Configurations which describe the topology of the LED volumes.

**Content/(Project Name)/[StageLevels](https://dev.epicgames.com/documentation/unreal-engine/stage-levels-folder-structure-in-unreal-engine?application_version=5.8)**

All the Level Assets that have both environment and stage Actors.

**Content/(Project Name)/[Tools](https://dev.epicgames.com/documentation/unreal-engine/tools-folder-structure-in-unreal-engine?application_version=5.8)**

Custom Blueprints including utilities and widgets, controls, Level Snapshot Filters and Presets, and Remote Control Presets. Also includes any related Blueprint Actors — structures, enums, and so on.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "We recommend using an organized naming convention for your Assets to help make it easy to find them in the Content Browser. Refer to the <a data-document-id=\"3234240\" href=\"https://dev.epicgames.com/documentation/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects?application_version=5.8\">Recommended Asset Naming Convention</a> for a best-practices example.",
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

Refer to the individual pages for the details of the recommended project structure inside each folder.

![A diagram of the recommended top-level project folders](https://dev.epicgames.com/community/api/documentation/image/4678a1e6-71c6-4d3b-926e-237656b055fb)

_A diagram showing the recommended top-level folder structure for your project in the Content Browser._
