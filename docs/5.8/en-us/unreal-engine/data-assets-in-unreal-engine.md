# Data Assets

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/data-assets-in-unreal-engine

> Application Version: 5.8

Information on Data Assets in Unreal Engine.

A **Data Asset** is an asset that stores data related to a particular system in an instance of its class.

- **Assets** can be made in the [Content Browser](content-browser-in-unreal-engine.md) using native classes that inherit from [UDataAsset](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Engine/UDataAsset?application_version=5.5). If you want data inheritance or a more complex hierarchy, we recommend creating Data Only Blueprint Classes.
- Inheriting from a [Primary Data Asset](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Engine/UPrimaryDataAsset?application_version=5.5) implements a **Primary Asset Id** and has asset bundle support, which allows it to be manually loaded and unloaded from the [Asset Manager](asset-management-in-unreal-engine.md).
- Instances of native subclasses can be created directly as Data Assets in the Unreal Editor and will use the name of the native class as the **PrimaryAssetType**. ![In the image above, when creating a new data asset in the editor, you will be prompted to choose from a list of native subclasses.](https://dev.epicgames.com/community/api/documentation/image/96a5f57b-26b2-4543-b562-b6bd277b488b)
- [Blueprint](blueprints-visual-scripting-in-unreal-engine.md) subclasses can be created to add variables and then subclassed again by Data Only Blueprint that sets those variables. With Blueprint subclasses, we recommend using Data Only Blueprints instead of the Data Asset instance to handle data inheritance and update the parent class.

## Creating a Data Asset

To inherit or create your own **Data Asset**, follow the steps below:

1. Navigate to **Tools** > **New C++ Class** then create a new class based on a **DataAsset**. ![Image](https://dev.epicgames.com/community/api/documentation/image/4ad56f92-a8c2-4626-a9cb-b42ca159e2ad)
2. Add your class data members. ```cpp USTRUCT() struct FMyAssetInfo { GENERATED_BODY() UPROPERTY(EditAnywhere) FString AssetName; UPROPERTY(EditAnywhere) UTexture2D* AssetThumbnail; ``` <!-- truncated: 10 of 22 lines --> — see [source](data-assets-in-unreal-engine.md)
3. Build your project.
4. In the Unreal Editor, right-click on the **Content Browser**, then select **Miscellaneous** > **Data Asset**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a5d5a284-e6bb-4f62-b8b3-58a601d9c0f4)
5. When prompted to choose your class for the data asset instance, your asset should be populated in the list. ![Image](https://dev.epicgames.com/community/api/documentation/image/5eb42f8a-d2d2-4a36-90be-802a55998553)
6. Open your **Data Asset Blueprint** to observe the member variables. ![Image](https://dev.epicgames.com/community/api/documentation/image/a0bf2635-4a90-4d87-9f3f-597b2f484ace)

When using [Property Specifiers](unreal-engine-uproperties.md), you can observe all of your member variables in an asset so designers can modify the data directly from the editor.

## Primary Data Asset

A **Primary Data Asset** is a Data Asset that implements a `GetPrimaryAssetId` function and has asset bundle support, which allows it to be manually loaded/unloaded from the Asset Manager.

The **PrimaryAssetType** is equal to the name of the first native class going up the hierarchy or the highest-level Blueprint class. For example, if you have a `UPrimaryDataAsset` **->** `UParentNativeClass` **->** `UChildNativeClass` **->** `DataOnlyBlueprintClass`, then the type will be a `ChildNativeClass`.

Alternatively, if you have a `UPrimaryDataAsset` **->** `ParentBlueprintClass` **->** `DataOnlyBlueprintClass`, then the type will be a `ParentBlueprintClass`.

To change this behavior, you can override the `GetPrimaryAssetId` function in your native class or copy those functions into a different native base class.

### Creating a Primary Data Asset

To inherit or create your own Primary Data Asset, follow the steps below:

1. Navigate to **Tools** > **New C++ Class,** then create a new class based on a PrimaryDataAsset.
2. Add your class members and override the **GetPrimaryAssetID** function. ```cpp UCLASS() class PROJECTExample_API UExampleDataAsset : public UPrimaryDataAsset { GENERATED_BODY() UPROPERTY(EditAnywhere) FString AssetName; UPROPERTY(EditAnywhere) UTexture2D* AssetThumbnail; ``` <!-- truncated: 10 of 15 lines --> — see [source](data-assets-in-unreal-engine.md)

## Loading and Unloading Assets

**Unreal Engine** automatically handles [Asset](assets-and-content-packs-in-unreal-engine.md) loading and unloading to provide developers a method to communicate with the Engine when each asset is needed. However, you may want precise control over when assets are discovered, loaded, and audited. For these cases, we recommend using the [Asset Manager](asset-management-in-unreal-engine.md).

### Asynchronous Asset Loading

Unreal Engine simplifies the process of asynchronously loading asset data. These methods work identically in development and with cooked data on devices, so you do not need to maintain two code paths for loading data on demand.

See [Asynchronous Asset Loading](asynchronous-asset-loading-in-unreal-engine.md) for documentation.
