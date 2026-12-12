# Virtual Assets Overview

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-virtual-assets-in-unreal-engine

> Application Version: 5.8

As projects grow larger and reach later stages of development, both the size and number of assets increase. This results in several common pain points:

- Syncing large projects from source control takes increasingly longer amounts of time for all developers. This potentially creates a high opportunity cost for syncing a new workspace.
- Larger projects use a large amount of hard drive space for each individual developer.
- Developers with slow internet speeds suffer from even slower syncs than their team members due to large file transfers and high data use.
- Source control systems often perform duplicate work, distributing multiple copies of identical files.

**Virtual Assets** provide a faster and more efficient method for syncing data among all members of your team as your project grows in size. The core goal of the Virtual Asset system is to reduce the disk space requirements of projects by storing editor bulk data separately from core asset metadata.

This guide provides an overview of how Virtual Assets work and how to use them in your project.

## How Virtual Assets Work

Many asset types store large amounts of unstructured data that is often not needed by every user when running the editor. The virtualized asset system can remove this rarely used data from the asset's package file (`.uasset`) and store it elsewhere on a shared network device where the data can be downloaded by the editor on demand instead. This is the [Derived Data Cache (DDC)](https://dev.epicgames.com/documentation/unreal-engine/using-derived-data-cache-in-unreal-engine?application_version=5.8).

![Diagram showing asset data passing through the virtualization process](https://dev.epicgames.com/community/api/documentation/image/90fe0d37-606d-4670-9ccc-696e917239a6)

_How asset data is virtualized._

For example, 
a [Texture](https://dev.epicgames.com/documentation/unreal-engine/textures-in-unreal-engine?application_version=5.8) only needs a thumbnail image and editor properties (such as coordinates and scale) to appear in the Content Drawer. The raw texture data (which makes up the vast majority of the package file) is used to generate the runtime texture data seen in the viewport window, which is stored in the DDC. If the system can load the runtime texture data from the DDC, then it doesn't need to load or access the raw texture data. So, in the case of textures, the raw texture data is what ends up virtualized.

![Using virtualized asset data at runtime.](https://dev.epicgames.com/community/api/documentation/image/5c533bd2-0d7d-4133-9c49-9eed36a1c0a2)

_How virtualized data is used at runtime._

## Benefits of Virtual Assets

Virtual Assets provide the following benefits. These are most strongly felt on large projects with growing data footprints, but can benefit projects of all sizes.

#### Sync to Projects Faster

Individual contributors only sync bulk data for files when they need them. This uses significantly less data, which can be beneficial if you do not have access to a high-speed connection, and reduces the amount of sync time needed to pull a project. This is especially useful on live service games with a large backlog of assets.

#### Store Less Data

Bulk data lives primarily in your source control or in a derived data cache in a centralized location rather than on individual developers' hard drives. This means that your projects use less hard drive space for your team members. The savings depend on what types of assets are in your project, but a 5x or greater reduction in hard drive use is common.

#### Reduce Duplication

If you have multiple workspaces for your project, this can result in duplicates of many identical files. If you use Virtual Assets with a shared DDC, these files are de-duplicated, further reducing the footprint on individual users' machines.

## Requirements for Virtual Assets

The following requirements must be met to use Virtual Assets in your project.

### Source Control

To use Virtual Assets, you need to integrate your project with Perforce. We recommend using the Unreal Editor check-in workflow as well, as this ensures that files will be virtualized when checked in.

### Shared DDC (Optional)

Using a Derived Data Cache is not required to use Virtual Assets, but we do recommend it, as these can have better performance than accessing Perforce. DDC backends should only be used as your cache storage, as DDCs are not usually safe for use as persistent storage.

### Internet Connectivity

Virtual Assets work well if your users have reasonable access to a shared data cache with a reliable, fast connection. Otherwise, it is reccomended to accomodate the sync time and storage space in advance, as the user may see noticeable hitches without a reliable internet connection.

Unreal Editor cannot continue execution after failing to pull a payload because of the high risk of data corruption. Instead, the user is presented with the option of retrying the pull operation or quiting the editor.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "We don't recommend the virtual assets system if your team does not have access to reliable internet connections.",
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

## How to Deploy Virtual Assets

Virtual Assets are currently disabled by default. You can enable them by adding the following properties in your project's `DefaultEngine.ini` file:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "DefaultEngine.ini",
  "code_preview": "[Core.ContentVirtualization]\n\tSystemName=Default\n\n\t[Core.VirtualizationModule]\n\tBackendGraph=VABackendGraph_Example\n\n\t[VABackendGraph_Example]\n\tPersistentStorageHierarchy=(Entry=SourceControlCache)\n\tCacheStorageHierarchy=(Entry=DDCCache)\n\tSourceControlCache=(Type=p4SourceControl, DepotRoot=[asset location])\n",
  "lines_of_code": 11,
  "id": 163513,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjM1MTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo0MiswMDowMCJ9--ab1071a2efc7fefa632926ae5ec171d0b0934e823133d434cc902264861798dc",
  "settings": {
    "is_hidden": false
  }
}
```

In the above example, replace "[asset location]" with the path to the location on your Perforce server where you want to store the virtualized payloads. Make sure your path is surrounded with quotation marks.

These settings enable virtualization for all assets that are currently supported. From this point on, any assets you commit to your repository using the editor or the Unreal Virtualization Tool will virtualize automatically. Once the payloads are virtualized, they are stored permanently in Perforce at the location you provided and will be temporarily cached in DDC using your project's usual DDC settings for faster access.

To check that a package is virtualized, hover over the asset in the content browser. If the tooltip's entry for Has Virtualized Data says `true`, the asset has been successfully converted to using the Virtual Asset system.

![Hover over an asset to verify that it virtualized](https://dev.epicgames.com/community/api/documentation/image/5162023c-7a26-42a2-a565-65a08eaf2821)

For more information about how to configure Virtual Assets, including the above config file, refer to the [Virtual Asset Quickstart Guide](https://dev.epicgames.com/documentation/unreal-engine/virtual-assets-quickstart-in-unreal-engine?application_version=5.8).

### How to Manually Target Files

If you want to virtualize assets without having to make changes to files, use the **Unreal Virtualization Tool** to convert them. The source code for this tool is located in `Engine\Source\Programs\UnrealVirtualizationTool\`. After you compile the Unreal Virtualization Tool, run it in a command line with the following arguments:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "-ClientSpecName=[Workspace Name] -Mode=Changelist -Changelist=[Changelist Number]",
  "lines_of_code": 1,
  "id": 163514,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjM1MTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo0MiswMDowMCJ9--16284f94deb1a71ad07d704701b954cf1df5e2b19ce3f11f4ad7c8e8f2808a3b",
  "settings": {
    "is_hidden": false
  }
}
```

- **ClientSpecName:** the name of the workspace to submit from.
- **Changelist:** The change list to virtualize and submit.

All files contained in the targeted Changelist will be converted to using Virtual Assets, then submitted.

### Define Your Project's Backend

**Backend graphs** define where Unreal Engine stores virtual assets in your project's backend. This is defined mainly by two lists:

- **CacheStorageHierarchy:** Fast backends used to speed up pulling operations. It is preferable to find payloads in these backends, but not essential.
- **PersistentStorageHierarchy:** Slower, but more reliable backends. You must always be able to find files in Persistent Storage.

When developers pull payloads, the system looks at the backends in CacheStorageHierarchy first, then if it does not find the requested data in one of those backends, it falls back to PersistentStorageHierarchy. If either list contains more than one backend entry, the system processes them in the same order they are listed, so they should be listed in order from fastest to slowest. Typically, CacheStorageHierarchy contains shared DDCs, whereas PersistentStorageHierarchy would refer to your source control system.

You can define a backend graph in your `DefaultEngine.ini` file alongside the other config variables for Virtual Assets. The following is an example backend graph with placeholder names:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "DefaultEngine.ini",
  "code_preview": "[VABackendGraph_Example]\n\tPersistentStorageHierarchy=(Entry=SourceControlCache)\n\tCacheStorageHierarchy=(Entry=DDCCache)\n\tSourceControlCache=(Type=p4SourceControl, DepotRoot=&quot;...&quot;)\n\tDDCCache=(Type=DDCBackend)",
  "lines_of_code": 5,
  "id": 163515,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjM1MTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo0MiswMDowMCJ9--71a7274341ca71688d33f515df692ded6bea73bf5cd3fcf70fed23392cd2e889",
  "settings": {
    "is_hidden": false
  }
}
```

To target a backend graph, set the `BackendGraph` variable under `[Core.ContentVirtualization]` to the name of the graph you want to use.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "DefaultEngine.ini",
  "code_preview": "[Core.ContentVirtualization]\n\tBackendGraph=VABackendGraph_FileSystem",
  "lines_of_code": 2,
  "id": 163516,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjM1MTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo0MiswMDowMCJ9--20189b27572e72ce36c737388c7b0dbd16276a82e69de978a44a87e4a324d5b2",
  "settings": {
    "is_hidden": false
  }
}
```

For more information about how to build a backend graph, refer to the [Backend Graphs for Virtual Assets](https://dev.epicgames.com/documentation/unreal-engine/backend-graphs-for-virtual-assets-in-unreal-engine?application_version=5.8) page.

## Guidelines for Virtual Assets

The following sections provide advice for how you should incorporate Virtual Assets into your project.

### Methods for Virtualizing Assets

If you are starting a new project, you should start using Virtual Assets immediately. This will give your team all the performance benefits without the problems that can occur if you add Virtual Assets later, providing the smoothest development experience.

If you are adding Virtual Assets to an existing project, then you need to consider whether you want to use manual, bulk, or rolling methods for adding this support. Which approach is right for your project depends on its scope and your production timeline.

#### Bulk Virtualization

Virtualizing an entire project all at once gains the best sync performance as quickly as possible, but becomes riskier the larger your project is. All binary content has to be checked in to make the switch possible. Additionally, all the bulk data for your project is pushed to the shared DDC at once, which poses potential security risks. This can result in significant disruptions to your project, which may be infeasable for especially large projects in later stages of production.

#### Virtualizing in Batches

To avoid disruptions, you can use a script to periodically run the Unreal Virtualization Tool with a pre-determined set of changelists, effectively virtualizing your assets in batches. This makes it possible to handle different teams or features in stages while ultimately ensuring you apply Virtual Asset use globally.

#### Manual Virtualization

Virtualizing only specific folders provides a greater degree of control over which assets have bulk data in your shared DDC, which also makes it easier to roll out Virtual Assets in stages. However, you will only improve sync performance in the features or folders that you have given direct attention to.

To get the most benefit immediately with the least disruption to your project, you should target the largest assets in your project. You can also safely target assets that haven't changed in a long time.

To ensure you apply the benefits of Virtual Assets widely, you can virtualize assets as team members save their files. While this will not catch assets that your team isn't actively working on, it ensures that Virtual Assets are introduced steadily over time.

#### Summary of Guidelines

- If you are starting a new project, you should start using Virtual Assets immediately.
- If your project is in mid or late production, you may not want to implement Virtual Assets on content you are heavily iterating, as this can disrupt your project. However, you could safely virtualize assets that your team has not changed for a long time.
- To limit the impact of switching to Virtual Assets on your project's stability, but still benefit from them, you can also target only the largest assets in your project.

## Caveats for Virtual Assets

Although Virtual Assets are beneficial, there are some cases where they can introduce complications to your project or lose effectiveness.

### Network and Asset Usage

Several factors in a user's network connection can reduce the effectiveness of the Virtual Asset system:

- Slow network connection to a DDC.
- No access to a DDC.
- Very few people using similar assets.

If any of the above are true, the bulk data pull might be so slow that users will compile and cook many or all assets locally. This uses the same amount of disk space and may take longer than just syncing upfront.
