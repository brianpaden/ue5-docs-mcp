# Data Driven Gameplay Elements

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/data-driven-gameplay-elements-in-unreal-engine

> Application Version: 5.8

**Data Driven Gameplay** helps mitigate the amount of work and complexity involved for games that have an extended lifetime. For example, some games may offer updates to users through an online service model. This model may adjust certain data parameters within that game to balance or add content based on user feedback.

Data Driven gameplay provides you with an interface to visualize and parameterize data creation and progression. You can move data to **Microsoft Excel** or other spreadsheet document that can be maintained and then imported to automatically take effect in the game.

**DataTables** and **CurveTables** can be imported into **Unreal Engine** through Excel documents. These Excel documents are .`xlsm` (macro enabled Excel documents) that have macro based export buttons to enable easily exporting to the intermediate data format, comma separated variables (`.csv`).

These documents reside in a single location to help make data easier to find and modify. You can download a sample `.xlsm` file by **Right-clicking** > **Save as** to download:

[Sample .xlsm file](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/81f1970c-12dc-478a-afe5-b8196a710e72/example.xlsm)

## Data Tables

Data Tables are a table of miscellaneous but related data grouped in a meaningful and useful way, where the data fields can be any valid `UObject` property, including asset references. Before a designer can import a CSV file into a DataTable, a programmer has to create the row container telling the engine how to interpret the data.

These tables consist of column names that have a 1:1 mapping to a given code based `UStruct` and its variables, which must inherit from `FTableRowBase` to be recognized by the importer.

The first column is expected to be named Name and contains the names by which each row is accessed for use in game. Subsequent columns have a variable name for a heading and below, in the same column, the data for that row/column intersection. Given this format, a single row maps 1:1 directly to the structure inherited from `FTableRowBase`.

We created the following CSV document to showcase a Gameplay Data example where a character may gain experience points in order to attain a "level up":

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "/** Structure that defines a level up table entry */\n\tUSTRUCT(BlueprintType)\n\tstruct FLevelUpData : public FTableRowBase\n\t{\n\t\tGENERATED_USTRUCT_BODY()\n\n\tpublic:\n\n\t\tFLevelUpData()\n\t\t: XPtoLvl(0)\n",
  "lines_of_code": 27,
  "id": 231138,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzExMzgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTozNToyOCswMDowMCJ9--b4fc1ed9d6c687813d9b903907f9adeb6863edb6ab92b106070f6b53d7e92251",
  "settings": {
    "is_hidden": false
  }
}
```

**CSV Document:**

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "Name,XPtoLvl,AdditionalHP,AchievementIcon\n\t1,0,0,&quot;Texture2d&#39;/Game/Textures/AchievementIcon1&#39;&quot;\n\t2,1000,9,&quot;Texture2d&#39;/Game/Textures/AchievementIcon2&#39;&quot;\n\t3,1000,10,&quot;Texture2D&#39;/Game/Textures/AchievementIcon3&#39;&quot;\n\t4,1500,12,&quot;Texture2D&#39;/Game/Textures/AchievementIcon4&#39;&quot;\n\t5,2000,14,&quot;Texture2D&#39;/Game/Textures/AchievementIcon5&#39;&quot;",
  "lines_of_code": 6,
  "id": 231139,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzExMzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTozNToyOCswMDowMCJ9--38226fd1824b3ef851a3d9f55cb0b8324197058c125f8e84e77aa1b67f3f03e6",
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
      "content": "The double quotes around the asset type are important for the property importing pipeline. Without them, the text is imported as <code>Texture2d</code>.",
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

### Data Table Importing Process

Follow the steps below to Import a CSV file:

1. Save your file out of Excel or another spreadsheet software with the `.csv` extension.
2. Open Unreal Editor, and click on **Import** in the **Content Browser**.
3. Navigate and select the CSV file you want to import as a DataTable. You can choose from the following **Import As** options: **DataTable** **CurveTable** **Float Curve** **Vector Curve** **Linear Color Curve** ![Image](https://dev.epicgames.com/community/api/documentation/image/fa014363-6413-4015-a901-a581fdc5da8e)
4. You can choose the **DataTable Row Type** from the drop down list. ![Image](https://dev.epicgames.com/community/api/documentation/image/3f163dc7-34c8-45bd-be6d-3268c65407e6)
5. Additional **Import Options** are available to use: ![Image](https://dev.epicgames.com/community/api/documentation/image/82fc7e72-a188-4bdd-a40d-7b015f0c1ab4)
6. This creates a DataTable object in the current directory of the **Content Browser**. ![Image](https://dev.epicgames.com/community/api/documentation/image/c8b6f81a-3535-4557-9cd3-664e8c16937f)
7. You can view the contents of the DataTable in the editor by **Double-clicking** on the object. You can update the object by **Right-clicking** on the object and selecting **Reimport** from the menu. ![Image](https://dev.epicgames.com/community/api/documentation/image/12becae9-24e9-4b47-baf8-2f92e2c9c9c3)

## Data Curves

**Data Curves** work in a similar manner to DataTables, however they only support floating point types. As with DataTables, the first column is named "Name" and contains the names by which each row is accessed for use in game.

Each column heading after the first stores the X-axis variable for a curve to be plotted. The data under this heading is the Y-axis value for the given row. Given this format, a single row corresponds to a curve that code can access and interpolate data along.

Below is an example table for damage progression:

|   | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| **Melee\_Damage** | 15 | 20 | 25 | 30 |
| **Melee\_KnockBack** | 1 | 2 | 4 | 8 |
| **Melee\_KnockBackAngle** | 10 | 45 | 60 | 65 |
| **Melee\_StunTime** | 0 | 1 | 5 | 7 |

## Curve Tables

**Curve Tables** are useful for defining two dimensional numeric data. You can edit Simple Curves and Rich Curves in the Curve Data Table Editor.

When creating a Curve Table, you can open the editor to edit curves in the table or curve view without needing to go back to the external program you created them with.

You can create Curve Tables in the Content Browser by navigating to the **Miscellaneous** section.

![curve-table-creation](https://dev.epicgames.com/community/api/documentation/image/6ac35585-e713-413a-af55-ada5bf982b09)

### Curve Table Importing Process

Follow the steps below to Import a CSV file:

1. Save your file out of Excel or another spreadsheet software with the `.csv` extension.
2. Open Unreal Editor, and click on **Import** in the **Content Browser**.
3. Navigate and select the CSV file you want to import as a Curve Table. You can choose from the following **Import As** options: **DataTable** **CurveTable** **Float Curve** **Vector Curve** **Linear Color Curve** ![Image](https://dev.epicgames.com/community/api/documentation/image/7d4bd224-80da-48bd-a15f-eefa4c1d8459)
4. Choose the **Curve Table Type** from the drop down list. Once selected, you will be prompted to choose your interpolation type between **Constant**, **Linear**, or **Cubic**. ![curve-table-creation](https://dev.epicgames.com/community/api/documentation/image/beef153c-fb12-4f4f-a3fd-63eed1892cec)
5. This creates a Curve Table object in the current directory of the **Content Browser**. ![curve-table-content-browser](https://dev.epicgames.com/community/api/documentation/image/59f24cb0-0a25-46ec-b861-0cafc8c107f9)
6. You can double-click your Curve Table to open the Curve Table editor. ![curve-table-editor-view](https://dev.epicgames.com/community/api/documentation/image/4090233a-7749-4445-81e7-b91f42706839)
7. To see your Curve Table data in graph form, click the graph button. ![curve-table-graph-view](https://dev.epicgames.com/community/api/documentation/image/2beffe8c-5f84-494e-bb31-e91b6ebc8795)
8. The **Curve Table View** allows multiple curves to be displayed. ![multi-curve-display](https://dev.epicgames.com/community/api/documentation/image/a549eca4-cbca-4800-8eb2-50922205dbf8)
9. You can **Rename** and **Delete** curves by right-clicking on a curve. ![Renaming Curves](https://dev.epicgames.com/community/api/documentation/image/8ef3cdbb-38c5-4a76-8643-6f0ac2789f10)

## Data Hookup

To use data from these tables is you must do place a Blueprint-exposed variable of either **FDataTableRowHandle** or **FCurveTableRowHandle**,
depending on if you want a DataTable or CurveTable.

From a content provider's point of view, this will expose a data field with two subfields:

| Subfield | Description |
| --- | --- |
| **DataTable/CurveTable** | this is the content reference to the table that holds the data. |
| **RowName** | this is the name in the first column of the row you wish to get data from. |

### Data Usage (C++)

Once you have the data hooked up, the handle structures provide the helper functions `FindRow()` and `GetCurve()` that provide you a way to retrieve either a struct or curve filled with data.

In the case of a `FCurveTableRowHandle`, an `FRichCurve` pointer is returned. The `FDataTableRowHandle`, however,
allows you to specify a structure in the template function call. This structure can be the final structure
or any of its parents in the inheritance hierarchy.

All structures and curves returned should not be cached further than the local scope of a function. This is to ensure that if the table is refreshed from re-import, the data changes take effect immediately and that no invalid pointers are accessed.

In the above DataTable example, the asset that is referenced is a lazy loaded asset (`TSoftObjectPtr` handles this).
If the Asset field type was set to `UTexture`, all of the assets would be loaded whenever the DataTable was loaded.

- [Related Document](en-us/unreal-engine/data-driven-gameplay-elements-in-unreal-engine.md)
