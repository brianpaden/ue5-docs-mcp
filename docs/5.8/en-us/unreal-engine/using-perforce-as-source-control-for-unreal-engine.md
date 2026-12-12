# Using Perforce as Source Control

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-perforce-as-source-control-for-unreal-engine

> Application Version: 5.8

Unreal Engine (UE) comes with an integrated method that allows people to work together on their projects using version control software called Perforce.
Source Control allows users on your team to share assets and code with one another, as well as providing a backup and history of changes so any files can be rolled back to an earlier version if something went wrong with the file.

## Workflow

In general and mostly for historical reasons, working with assets in the Unreal Editor follows the workflow of Perforce.
Files known as Assets (extension .uasset and .umap) are mainly what the Editor works with.
These files are binary, so cannot be opened as text or merged in a text-based merge tool. For this reason, when working on a file the Editor will lock that file (this is known as **Checking Out** in Perforce nomenclature) so that other users cannot concurrently edit it. When the user is done with editing the file(s) they have locked, they check in, or commit those files, uploading the changes to the server and releasing the lock on the file.

## Using Perforce with Unreal Engine

```json
{
  "type": "include",
  "excerpt_id": 2915,
  "excerpt_assignment_id": 3752,
  "blocks": [
    {
      "type": "header",
      "content": "Setting up a Perforce Server on your Local Machine",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "callout",
      "callout_type": "tip",
      "blocks": [
        {
          "type": "paragraph",
          "content": "To avoid potential integration issues with our tools, such as <a data-document-id=\"3234331\" href=\"https://dev.epicgames.com/documentation/unreal-engine/unreal-game-sync-ugs-for-unreal-engine?application_version=5.8\">UnrealGameSync</a>, we recommend running a <strong>case-insensitive</strong> Perforce server.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "There are two ways of running the Perforce server, <strong>P4D</strong> and <strong>P4S</strong>. P4D runs while an instance of the command line is running, so it is usually only used for spot-maintenance tasks.\nP4S is the service-based equivalent of P4D as it allows you to run the server in the background. The service is usually installed and started when you install the Perforce server tools.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "callout",
      "callout_type": "note",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Sometimes the service does not get run automatically. To turn the service on in Windows, first go into the <strong>Control Panel -&gt; Administrative Tools -&gt;Services applet</strong>.\nThen find the Perforce service in the list and start it:",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "image",
          "image_id": 26982421,
          "caption": "",
          "alt_text": "",
          "image": {
            "id": 26982421,
            "file_name": "SC_Enable_P4_Service.png",
            "file_size": 3694,
            "content_type": "image/png",
            "created_at": "2026-07-22T15:43:11.617+00:00",
            "height": 20,
            "width": 1384,
            "storage_key": "71bcf2d1-ee08-45a1-b69a-750aed4afea7",
            "context": "documentation"
          },
          "storage_key": "71bcf2d1-ee08-45a1-b69a-750aed4afea7",
          "context": "documentation",
          "width": null,
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Once the service is running, you can connect to your server using <strong>P4Admin</strong>. If this is the first connection to your server, then you can make a new user in the initial connection dialog:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26982422,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26982422,
        "file_name": "SC_P4_Setup.png",
        "file_size": 22654,
        "content_type": "image/png",
        "created_at": "2026-07-22T15:43:11.747+00:00",
        "height": 220,
        "width": 512,
        "storage_key": "4101d5d1-1c3c-49c2-b576-99242b129b22",
        "context": "documentation"
      },
      "storage_key": "4101d5d1-1c3c-49c2-b576-99242b129b22",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Fill in the connection information for your Perforce server and press okay. Once you have connected to the server in P4Admin, you can make new depots, users, and groups pretty easily.\nUse P4V and the Unreal Editor to connect to the server with the credentials you supplied in the initial connection dialog.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "callout",
      "callout_type": "tip",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Check out the <a href=\"http://www.perforce.com/perforce/doc.current/manuals/p4admin/p4admin.pdf\">P4Admin Documentation</a> for more in-depth information on the ins and outs of Perforce.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "P4 Typemap",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Before you start adding files to your depot, you should set up your <strong>P4 Typemap</strong> so Perforce knows how to treat Unreal file types.\nSetting the typemap will affect how files get set to read only or writable inside of Perforce. However to do this, you will need to open\na new command prompt and set up some p4 environment variables.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "p4 set P4USER=your.username\n\tp4 set P4PORT=localhost:1666",
      "lines_of_code": 2,
      "id": 187282,
      "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyODIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MzozNiswMDowMCJ9--15848035a3c70481509929760217cb1b3ab494b760530a724382c2a40bffb82c",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Replace the values above with your respective username and connection address.\nOpen the typemap by entering the following in the command prompt.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "p4 -P &lt;PASSWORD&gt; typemap",
      "lines_of_code": 1,
      "id": 187283,
      "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyODMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MzozNiswMDowMCJ9--6470332fe0f746c76d9ce671f1b9802a640c33920a4a56792579bffc86a654a8",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You will then see a text window open; this is your server's typemap. The typemap below is an example that we have used in the past:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "# Perforce File Type Mapping Specifications.\n\t#\n\t#  TypeMap:             a list of filetype mappings; one per line.\n\t#                       Each line has two elements:\n\t#\n\t#                       Filetype: The filetype to use on &#39;p4 add&#39;.\n\t#\n\t#                       Path:     File pattern which will use this filetype.\n\t#\n\t# See &#39;p4 help typemap&#39; for more information.\n",
      "lines_of_code": 25,
      "id": 187284,
      "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyODQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MzozNiswMDowMCJ9--7ff51ab856916528107e46a2a2727b256ea477cfe31d7966c826c4900a248e72",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Once edited, save the file by pressing <strong>Ctrl+S</strong> on your keyboard and then exit. The command prompt should then show <strong>Typemap saved</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "P4 Ignore",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "There might be files that you want ignored when addign client files to the depot or when reconciling client workspaces.\nTo help with this, you can specify a <strong>P4 Ignore</strong> file.\nThe default name for this file is <code>.p4ignore</code>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The following is an example of Epic's <code>.p4ignore</code> file:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "# Here you can specify files to ignore when adding files to the depot.\n\t#\n\t# The syntax for P4IGNORE files is not the same as Perforce syntax.\n\t# Instead, it is similar to that used by other versioning systems:\n\t#\n\t# - Files are specified in local syntax\n\t# - a # character at the beginning of a line denotes a comment\n\t# - a ! character at the beginning of a line excludes the file specification\n\t# - a * wildcard matches substrings.\n\t#\n",
      "lines_of_code": 70,
      "id": 187285,
      "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyODUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MzozNiswMDowMCJ9--77ade583f8e57cd4bb4f890ccbf491250f87cee035f68a8d6cf0326c810721de",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "For more information about ignore files, see the <a href=\"https://www.perforce.com/manuals/cmdref/Content/CmdRef/P4IGNORE.html\">P4IGNORE</a> documentation page on Perforce's documentation site.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Server on your Local Network",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You can set up a server on your local network for people to use to collaborate with one another.\nTo do this, follow the steps above on the server and connect using the server's name or IP from your clients.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Cloud Provider",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "There are various cloud providers that allow you to host Perforce servers off-site and to collaborate remotely.\nA quick search online for <strong>Perforce Hosting</strong> should turn up a few results. Each hosting provider is different, but all should end up with a set of credentials\nthat you can use to connect. See also <strong>Connecting from Unreal Editor</strong> below for a note about connecting to Perforce cloud providers.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Setting up a Local Workspace",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "To work with files that are under Perforce control, you will need to set up a Workspace so that the files can be managed on your local machine. You can do this via P4V by opening up the <strong>Workspaces</strong> tab in the <strong>View</strong> dropdown:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26982423,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26982423,
        "file_name": "SC_View_Workspace.png",
        "file_size": 20594,
        "content_type": "image/png",
        "created_at": "2026-07-22T15:43:11.816+00:00",
        "height": 460,
        "width": 266,
        "storage_key": "3210dbc5-ff83-4b30-a53b-018574a4ed5e",
        "context": "documentation"
      },
      "storage_key": "3210dbc5-ff83-4b30-a53b-018574a4ed5e",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "To create a new workspace, right-click in the Workspace window and select the <strong>New Workspace</strong> option. Then enter a name for your workspace and a location where you want the files to be on your\nlocal machine, the Workspace Root.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26982424,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26982424,
        "file_name": "SC_New_Workspace.png",
        "file_size": 38855,
        "content_type": "image/png",
        "created_at": "2026-07-22T15:43:11.987+00:00",
        "height": 410,
        "width": 671,
        "storage_key": "d8d7d497-1834-4571-bffc-f70f55f78d5a",
        "context": "documentation"
      },
      "storage_key": "d8d7d497-1834-4571-bffc-f70f55f78d5a",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Once you have a server and a workspace, you will want to start adding files to it. For the moment, this needs to be done initially outside the Editor via P4V. If you already have a workspace that someone else has set up with some files already, you can skip ahead.\nWhen you create a new project, you can choose whether it incorporates C++ code and Blueprint elements. If you are using C++ code in your project, you will see a <strong>Source/</strong> directory as well.\nYou should initially add only the following directories of your project:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26982425,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26982425,
        "file_name": "SC_P4_Files_To_Add.png",
        "file_size": 30526,
        "content_type": "image/png",
        "created_at": "2026-07-22T15:43:12.077+00:00",
        "height": 250,
        "width": 600,
        "storage_key": "617bfbe2-14c4-4f84-a466-f0e6b6d4ac03",
        "context": "documentation"
      },
      "storage_key": "617bfbe2-14c4-4f84-a466-f0e6b6d4ac03",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Folders and files highlighted in <strong>Green</strong> should be added to your depot. The Binaries folder in <strong>Yellow</strong> is optional, depending on how your team wants to work together. It is not required if every team member is going to compile their\neditor/game themselves, but should be included in the <strong>initial add</strong> if any team members will just be grabbing a version from the depot to create content.\nNote that the server typemap setup above should mean that coders can compile their binaries without them being set to be <strong>Read-Only</strong> by Perforce.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Adding Files to Perforce",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Adding files to Perforce is something that can be accomplished in the few following steps.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "ordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "To add files/folders to Perforce, first select the files/folders in P4V and then right-click and select the <strong>Mark For Add</strong> option.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26982426,
            "caption": "",
            "alt_text": "",
            "image": {
              "id": 26982426,
              "file_name": "SC_P4_Mark_For_Add.png",
              "file_size": 5044,
              "content_type": "image/png",
              "created_at": "2026-07-22T15:43:12.183+00:00",
              "height": 43,
              "width": 300,
              "storage_key": "fafb3ec1-d350-457f-8e8d-f0b8b23d8e96",
              "context": "documentation"
            },
            "storage_key": "fafb3ec1-d350-457f-8e8d-f0b8b23d8e96",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "This will add the files to your default change list. All files that you add can be seen in the Pending change lists tab:",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26982427,
            "caption": "",
            "alt_text": "",
            "image": {
              "id": 26982427,
              "file_name": "SC_View_Pending_Changelists.png",
              "file_size": 4618,
              "content_type": "image/png",
              "created_at": "2026-07-22T15:43:12.306+00:00",
              "height": 36,
              "width": 532,
              "storage_key": "659ec6e0-854b-4b59-8a97-fa56ada9f693",
              "context": "documentation"
            },
            "storage_key": "659ec6e0-854b-4b59-8a97-fa56ada9f693",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "To submit something, first right-click on the change list and then select <strong>Submit</strong>. Then enter a change list description and click the Submit button.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26982428,
            "caption": "",
            "alt_text": "",
            "image": {
              "id": 26982428,
              "file_name": "SC_P4_Submit_Files.png",
              "file_size": 117331,
              "content_type": "image/png",
              "created_at": "2026-07-22T15:43:12.408+00:00",
              "height": 352,
              "width": 604,
              "storage_key": "fcca3c09-0af9-422f-948a-031ccd83a751",
              "context": "documentation"
            },
            "storage_key": "fcca3c09-0af9-422f-948a-031ccd83a751",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you want to start work on a project that someone else has already started, you will need to get the latest revision from Perforce using P4V.\nTo do this, find the project in the Depot View in P4V and then <strong>Right-click</strong> on the project you want to get and select <strong>Get Latest Revision</strong>.\nThis will download all the files to the location you specified for your Workspace Root above.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Connecting from Unreal Editor",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You can connect to your Perforce server right from the Editor by clicking on the <strong>Source Control</strong> icon on the <strong>Toolbar</strong>:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26982429,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26982429,
        "file_name": "SC_UE4_SC_Enable.png",
        "file_size": 5226,
        "content_type": "image/png",
        "created_at": "2026-07-22T15:43:12.607+00:00",
        "height": 61,
        "width": 98,
        "storage_key": "8cf2e072-7a3a-4727-8fa6-e47bae6b2739",
        "context": "documentation"
      },
      "storage_key": "8cf2e072-7a3a-4727-8fa6-e47bae6b2739",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Once open, choose Perforce as the provider from the Source Control Login dialog and enter your login credentials.\nIf you have a workspace already set up (that the current project is inside of), your login credentials should be populated automatically.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26982430,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26982430,
        "file_name": "SC_P4_UE4_Setup.png",
        "file_size": 40885,
        "content_type": "image/png",
        "created_at": "2026-07-22T15:43:12.721+00:00",
        "height": 211,
        "width": 588,
        "storage_key": "a81cb0ff-d29a-4c29-ad28-4e40ba5eae0a",
        "context": "documentation"
      },
      "storage_key": "a81cb0ff-d29a-4c29-ad28-4e40ba5eae0a",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "callout",
      "callout_type": "note",
      "blocks": [
        {
          "type": "paragraph",
          "content": "When using some servers, including many cloud providers - you may need to enter the Host and Password to access your depot from the Editor. You can do this by opening the advanced field at the bottom of the Perforce login dialog:",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "image",
          "image_id": 26982431,
          "caption": "",
          "alt_text": "",
          "image": {
            "id": 26982431,
            "file_name": "SC_P4_UE4_Setup_Advanced.png",
            "file_size": 61674,
            "content_type": "image/png",
            "created_at": "2026-07-22T15:43:12.867+00:00",
            "height": 256,
            "width": 593,
            "storage_key": "b6f70db3-9a73-44e9-8d87-7cb0fae25ec1",
            "context": "documentation"
          },
          "storage_key": "b6f70db3-9a73-44e9-8d87-7cb0fae25ec1",
          "context": "documentation",
          "width": null,
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "3joe",
  "settings": {
    "is_hidden": false
  }
}
```
