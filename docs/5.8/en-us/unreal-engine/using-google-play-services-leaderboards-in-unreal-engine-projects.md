# Using Google Play Services Leaderboards

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-google-play-services-leaderboards-in-unreal-engine-projects

> Application Version: 5.8

![Banner Image](https://dev.epicgames.com/community/api/documentation/image/134edf1b-e9ec-4c93-af3e-de3f099995c7)

## Configuration

Please see [Leaderboards | Play Games Services | Google Developers](https://developers.google.com/games/services/common/concepts/leaderboards) for information on setting up the Google Play Game Services for your application.

For your Unreal Project:

1. In the **Edit** menu in **Unreal Editor**, select **Project Settings** to view the configuration options for your project. ![Open Project Settings](https://dev.epicgames.com/community/api/documentation/image/9e056f20-8798-4f0f-955a-e8f9036a21f9)
2. On the left, Select the **Platforms: Android** tab. Navigate to the **Google Play Services** section and configure project for Google Play services platform. ![Configure project for Google Play services](https://dev.epicgames.com/community/api/documentation/image/9ce15a53-a952-4dc2-a8fc-006186ef52e2)
3. In the **Google Play Services** section, check the **Enable Google Play Support** option.
4. Enter the App ID for your game in the **Games App ID** field.
5. Enter your Google Play License Key in the **Google Play License Key** field.
6. Add an element to the **Leaderboard Map**.
7. In the **Leaderboard Map** you'll need to enter a **Name** that is only used within your Unreal Project and the **Leaderboard ID** you set up in your Google Play Services. ![Set other options in the Google Play Services section](https://dev.epicgames.com/community/api/documentation/image/e520f91f-5227-4404-9310-643d62964e90) All of these values are available in the Google Play Developer Console for your App and Game Services.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Since the <strong>Name</strong> value in the achievement map is only a mapping for the Google Play Services <strong>Leaderboard ID</strong>, and iOS is directly referred to by their <strong>Leaderboard Reference</strong>, and if you are releasing on both Android and iOS platforms, enter the Leaderboard Reference from your iOS Game Center settings as your <strong>Name</strong> so you only have to call one node regardless of platform.",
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
  "type": "include",
  "excerpt_id": 2900,
  "excerpt_assignment_id": 3249,
  "blocks": [
    {
      "type": "header",
      "content": "Reading from a Leaderboard",
      "level": 2,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The <strong>Read Leaderboard Integer</strong> node will request from the platform's game service (currently iOS Game Center, or Google Play Services), the value stored on the given <strong>Stat Name</strong> for the provided <strong>Player Controller</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Note that it is a <strong>latent</strong> node, and thusly has a number of execution output pins. The top most is a \"pass through,\" that works like any other execution output pin. The other two pins (<strong>On Success</strong>, and <strong>On Failure</strong>) will execute when the online service returns (or fails to return) a value. The value of <strong>Leaderboard Value</strong> before a successful return (or if the service fails to get a response) will be <code>0</code>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<strong>In Blueprints:</strong>",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The example below is from the <strong>Global Game Instance</strong> Blueprint in the Unreal Match 3 sample game. In these few nodes we're calling the <strong>Read Leaderboard Integer</strong> node for the Player Controller at Player Index 0 on the Stat Name (Leaderboard) \"Match3HighScore\":",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26945312,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26945312,
        "file_name": "readLeaderboard.png",
        "file_size": 35505,
        "content_type": "image/png",
        "created_at": "2026-06-12T19:17:31.122+00:00",
        "height": 176,
        "width": 652,
        "storage_key": "7232b721-5224-45e3-b8e9-3ecc2def43df",
        "context": "documentation"
      },
      "storage_key": "7232b721-5224-45e3-b8e9-3ecc2def43df",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Writing to a Leaderboard",
      "level": 2,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The <strong>Write Leaderboard Integer</strong> node will send the given integer <strong>Stat Value</strong> to the leaderboard specified in <strong>Stat Name</strong> for the provided <strong>Player Controller</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<strong>In Blueprints:</strong>",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The example below is from the <strong>VictoryScreen</strong> Blueprint in the Unreal Match 3 sample game. When the victory (or defeat) screen is shown, it will check to see if on load Unreal Match 3 was able to retrieve a high score, then if it was able to it will submit the latest high score to the leaderboard. There is some additional checking before this to see if the new highscore is more than the one that was pulled during the app startup, but even if that wasn't there, the iOS and Android leaderboard systems will only accept values greater than what they currently store.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26945313,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26945313,
        "file_name": "writeLeaderboard.PNG",
        "file_size": 79244,
        "content_type": "image/png",
        "created_at": "2026-06-12T19:17:31.314+00:00",
        "height": 275,
        "width": 935,
        "storage_key": "861ee4fc-8c34-4b16-99a3-5c0bcf70beb1",
        "context": "documentation"
      },
      "storage_key": "861ee4fc-8c34-4b16-99a3-5c0bcf70beb1",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Showing the Platform Specific Leadboard",
      "level": 2,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The <strong>Show Platform Specific Leaderboard Screen</strong> will show the leaderboard specified by <strong>Category Name</strong> on the device.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<strong>In Blueprints:</strong>",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The example below is from the <strong>GameOverButtons</strong> Blueprint Widget in the Unreal Match 3 sample game. When the <strong>ShowScores</strong> button is pressed, the game will attempt to show the leaderboard.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26945314,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26945314,
        "file_name": "showLeaderboard.png",
        "file_size": 30412,
        "content_type": "image/png",
        "created_at": "2026-06-12T19:17:31.585+00:00",
        "height": 112,
        "width": 746,
        "storage_key": "5778d8f4-4c32-49db-a695-679e4c8448c4",
        "context": "documentation"
      },
      "storage_key": "5778d8f4-4c32-49db-a695-679e4c8448c4",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "eQP5",
  "settings": {
    "is_hidden": false
  }
}
```
