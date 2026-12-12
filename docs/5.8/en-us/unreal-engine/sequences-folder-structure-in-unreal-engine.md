# Sequences Folder Structure

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sequences-folder-structure-in-unreal-engine

> Application Version: 5.8

![The recommended Media folder structure in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/5d3f6d7f-5d97-427b-a1f8-e5937219a464)

The **Sequences** folder contains all **Level Sequences** and **Animations**, grouped by sequence abbreviation (CE, CP, and SJ in the example shown).

The **Edits** subfolder contains edits that apply to the entire project's sequences taken together. Each individual sequence folder also has an **Edits** subfolder, which applies specifically to that sequence only.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This sample uses the format <code>(Sequence Code)_(Setup)_(Camera or Anim Pass)_(Take)</code>. However, this is only an example take-naming convention. Use whatever naming system for your takes that makes sense for your project. The important point is for the naming system to be consistent.",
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

- Edits EDIT\_Origin\_00\_01 EDIT\_Origin\_0A\_07
- CE (Sequence Abbreviation) Takes - Sorted by shot name and take number CE\_00\_0A\_01 LS\_CE\_00\_0A\_01 SNAP\_CE\_00\_0A\_01 CE\_00\_0A\_01\_Subscenes LS\_Actor01\_CE\_00\_0A\_01 LS\_Actor02\_CE\_00\_0A\_01 Animations A\_CE\_00\_0A-01\_Actor02 Shots Previs Techvis Edits EDIT\_CE\_00\_01 EDIT\_CE\_0G\_99 Sublevels CE\_Lighting CE\_Chr

![A diagram of the recommended Sequences folder structure](https://dev.epicgames.com/community/api/documentation/image/ede6dbb6-96f1-4597-87d3-eee66e4cf88b)

_A diagram showing the recommended Sequences folder structure for your project in the Content Browser._
