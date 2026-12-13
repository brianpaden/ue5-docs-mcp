# Enabling the Proxy Geometry Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/enabling-the-proxy-geometry-tool-in-unreal-engine

> Application Version: 5.8

Product documentation including reference and guides for Unreal Engine 5

Before your can use the Proxy Geometry tool you will first need to enable it. In the following How - To we will take a look at how you go about enabling the Proxy Geometry tool in your UE5 projects.

## Steps

1. First launch your UE5 project and once it has opened, open up the Project Settings by going to the main toolbar and selecting **Edit > Project Settings**.

   ![Project Settings](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/c5d35469-dac7-4de8-9d94-d95fd5f07e5d/01-project-settings.png)

   Click image for full size.
2. Once the Project Settings is open, go to **Editor > Hierarchical LOD Mesh Simplification** and under the **General** section click the **Hierarchical LOD Mesh Reduction Plugin** and then select the **ProxyLODMeshReduction** plugin.

   ![ProxyLODMeshReduction plugin](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/dd81a59f-3e78-4c39-a4f4-c3296165df37/02-proxy-lod-mesh-reduction-plugin.png)

   Click image for full size.
3. Then go to **Tools** and then click on the **Merge Actors** option.

   ![Merge Actors option](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/49199c20-ecb0-46f4-b97b-6e60c3b4463a/04-merge-actors-option.png)

   Click image for full size.

## End Result

When the Merge Actors tools is open, you should see two icons at the top. Click on the second icon to access the options for the Proxy Geometry Tools.

![Proxy Geometry Tools](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/1902394c-f52e-422c-a378-db9318ea26d7/05-proxy-geometry-tools.png)

Click image for full size.

> [!TIP]
>
> Note that all options will be grayed out until a Static Mesh that is placed in a level is selected.
