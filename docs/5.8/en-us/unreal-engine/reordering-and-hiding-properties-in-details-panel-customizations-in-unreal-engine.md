# Reordering and Hiding Properties

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/reordering-and-hiding-properties-in-details-panel-customizations-in-unreal-engine

> Application Version: 5.8

Details Panel Customizations can change the order in which properties appear in the Details Panel, as well as show or hide properties that wouldn't ordinarily be visible. This page provides instructions on how to show, hide, and reorder both properties and categories.

## Prerequisites

This page uses the [Details Panel Customization Quickstart](https://dev.epicgames.com/documentation/unreal-engine/details-panel-quickstart-guide-for-unreal-engine?application_version=5.8) tutorial as the basis for its examples and refers to the following:

- FCustomDataProperty – A custom struct consisting of the following: TSoftObjectPtr<UTexture> CustomTexture FName CustomName FString CustomString Int32 CustomInt
- ACustomActor – A simple Actor with the following added properties: TSoftObjectPtr<UStaticMesh> CustomMesh float CustomFloat bool CustomBool FCustomDataProperty CustomData
- FCustomDataPropertyCustomization – A Property Type Customization for FCustomDataProperty.
- FCustomClassDetailsCustomization – A Detail Customization for ACustomActor.

You should also review [Refreshing the Details Panel](https://dev.epicgames.com/documentation/unreal-engine/refreshing-custom-details-panels-in-unreal-engine?application_version=5.8) if you want to show or hide details based on changes made by the user.

## Properties

### Reorder Properties

You can re-order properties by changing the order in which you make **AddProperty** calls. The Class Details customization in the [Details Panel Quickstart](https://dev.epicgames.com/documentation/unreal-engine/details-panel-quickstart-guide-for-unreal-engine?application_version=5.8) includes an example of re-ordering properties. The original property declarations for `ACustomActor` are as follows:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomActorClass.h",
  "code_preview": "UPROPERTY(EditAnywhere)\n\tTSoftObjectPtr&lt;UStaticMesh&gt; CustomMesh;\n\n\tUPROPERTY(EditAnywhere)\n\tfloat CustomFloat;\n\n\tUPROPERTY(EditAnywhere)\n\tbool CustomBool;\n\n\tUPROPERTY(EditAnywhere)\n",
  "lines_of_code": 11,
  "id": 150552,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--f10debbe2368949dda21d8faca0fa623fc92f23e8b4eaaa0c17faf623bce1f8f",
  "settings": {
    "is_hidden": false
  }
}
```

Normally, CustomMesh and CustomFloat would appear first in the Details Panel. However, the `FCustomClassDetailsCustomization::CustomizeDetails` function adds them to the details panel as follows:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomActorClassCustomization.h",
  "code_preview": "CustomCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomData));\n\tCustomCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomBool));\n\tCustomCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomMesh));\n\tCustomCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomFloat));",
  "lines_of_code": 4,
  "id": 150553,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--8a3955fd5ff662d10cde63fe75d77197b0ba8992ab512694f519f530d12e6bba",
  "settings": {
    "is_hidden": false
  }
}
```

This results in CustomData and CustomBool appearing first. Similarly, any other custom **Slate** elements will appear in the order that you add them.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you do not add a property in your <strong>Details Customization</strong>, it uses the default order and the default category for your actor. See <strong>Hide Properties</strong> below for information on how to avoid displaying properties.",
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

### Hide Properties

Use `IDetailCategoryBuilder::HideProperty` to selectively hide properties that would normally appear due to their UPROPERTY specifiers.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomClassDetailsCustomization.cpp",
  "code_preview": "DetailBuilder.HideProperty(FCustomDataProperty::StaticStruct()-&gt;GetFName());",
  "lines_of_code": 1,
  "id": 150554,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--266add7d2f8a3dbef353c1e3fcce59edb4a1972d887ebabf1e879276f2ef491f",
  "settings": {
    "is_hidden": false
  }
}
```

## Categories

### Reorder Categories

Use `IDetailCategoryBuilder::SortCategories` to set the order your custom categories render in.

`IDetailCategoryBuilder::SortCategories` takes a delegate with the signature `void FunctionName (const TMap<FName, IDetailCategoryBuilder*>&)`. Any functions you use for this delegate must be static functions. The [TMap](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/Containers/TMap?application_version=5.5) is a map of all the categories added by your custom class. Once you fetch a category from it, use `IDetailCategoryBuilder::SetSortOrder` to change what order the categories appear in. `IDetailCategoryBuilder::SetSortOrder` always sorts from lowest to highest.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomClassDetailsCustomization.h",
  "code_preview": "static void SortCustomDetailsCategories(const TMap&lt;FName, IDetailCategoryBuilder*&gt;&amp; AllCategoryMap);",
  "lines_of_code": 1,
  "id": 150555,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--082ec8a59bf7a8c4e86c6dc8c5f038f6d1d5084e56f3f5c626e415156a57ab50",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomClassDetailsCustomization.cpp",
  "code_preview": "//Custom details with two category names.\n\n\tvoid FCustomClassDetailsCustomization::CustomizeDetails(IDetailLayoutBuilder&amp; DetailBuilder)\n\t{\n\t\tIDetailCategoryBuilder&amp; CustomCategory = DetailBuilder.EditCategory(FName(&quot;Custom Settings&quot;));\n\t\tIDetailCategoryBuilder&amp; DataCategory = DetailBuilder.EditCategory(FName(&quot;Data&quot;));\n\t\tCustomCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomBool));\n\t\tCustomCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomMesh));\n\t\tDataCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomData));\n\t\tDataCategory.AddProperty(GET_MEMBER_NAME_CHECKED(ACustomActor, CustomFloat));\n",
  "lines_of_code": 20,
  "id": 150556,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--b1200bdc16d846e50ad790b0d51ce554ec493a270d9a86eac8392002f6dbb806",
  "settings": {
    "is_hidden": false
  }
}
```

### Hide Categories

Use `IDetailCategoryBuilder::HideCategory` to hide an entire category. You can use categories you defined with UPROPERTY specifiers or one you defined as part of a detail customization. Provide the `FName` of the category.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomClassDetailsCustomization.cpp",
  "code_preview": "void FCustomClassDetailsCustomization::CustomizeDetails(IDetailLayoutBuilder&amp; DetailBuilder)\n\t{\n\t\tFName CustomCategoryName = FName(&quot;Custom Settings&quot;);\n\t\tIDetailCategoryBuilder&amp; CustomCategory = DetailBuilder.EditCategory(CustomCategoryName);\n\t\tDetailBuilder.HideCategory(CustomCategoryName);\n\t}",
  "lines_of_code": 6,
  "id": 150557,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--0c7d7f9d655b24514e262e806b0c64046faeafc5c3e8edd40453116a7c59dba6",
  "settings": {
    "is_hidden": false
  }
}
```

### Advanced Categories

Use `IDetailCategoryBuilder::SetShowAdvanced` to designate a category to show only when you expand the **Advanced** section of the **Details Panel**.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "CustomClassDetailsCustomization.cpp",
  "code_preview": "void FCustomClassDetailsCustomization::CustomizeDetails(IDetailLayoutBuilder&amp; DetailBuilder)\n\t{\n\t\tFName CustomCategoryName = FName(&quot;Custom Settings&quot;);\n\t\tIDetailCategoryBuilder&amp; CustomCategory = DetailBuilder.EditCategory(CustomCategoryName);\n\t\tCustomCategory.SetShowAdvanced(true);\n\t}",
  "lines_of_code": 6,
  "id": 150558,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA1NTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0Mzo1OCswMDowMCJ9--4e4a55fbe58e1808f6c3df841e7a84c92cd3e256c07571683da94228890c0490",
  "settings": {
    "is_hidden": false
  }
}
```
