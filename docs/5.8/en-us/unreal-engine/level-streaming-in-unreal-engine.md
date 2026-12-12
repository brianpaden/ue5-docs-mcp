# Level Streaming

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/level-streaming-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "include",
  "excerpt_id": 2928,
  "excerpt_assignment_id": 3829,
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Level Streaming feature makes it possible to load and unload map files into memory as well as toggle their visibility during play. This makes it possible to have worlds broken up\ninto smaller chunks so that only the relevant parts of the world are taking up resources and being rendered at any point. If done properly, this allows for the creation of very\nlarge, seamless games that can make the player feel as if they are playing within a world that dwarfs them in size.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "EgEj",
  "settings": {
    "is_hidden": false
  }
}
```

- [Related Document](en-us/unreal-engine/level-streaming-in-unreal-engine.md)

## World Composition

World Composition is a specific form of level streaming used to create large worlds. Levels are arranged in a planar grid, and streamed in as the player approaches them.

- [Related Document](en-us/unreal-engine/level-streaming-in-unreal-engine.md)

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "World Composition is a legacy system used for level streaming. We recommended you use <a data-document-id=\"4986635\" href=\"https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine?application_version=5.8\">World Partition</a> for level streaming in projects using Unreal Engine 5.0 or later.",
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
