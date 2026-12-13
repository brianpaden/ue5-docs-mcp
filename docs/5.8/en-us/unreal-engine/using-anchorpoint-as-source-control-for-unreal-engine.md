# Using Anchorpoint as Source Control

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-anchorpoint-as-source-control-for-unreal-engine

> Application Version: 5.8

How to use Anchorpoint to manage version control for Unreal Engine.

**[Anchorpoint](https://www.anchorpoint.app/)** is a Git-based version control application built for artists and game teams that is integrated with Unreal Engine. It adds file locking, Git LFS management, and a metadata layer on top of standard Git, and supports any Git hosting provider, including GitHub, GitLab, Gitea, and Azure DevOps.

You can use Anchorpoint for your Unreal Engine projects by installing the following:

- The [Anchorpoint plugin for Unreal Engine](https://docs.anchorpoint.app/integrations/unreal/) (available on [Fab](https://dev.epicgames.com/documentation/fab/fab-documentation)).
- The [Anchorpoint desktop application](https://www.anchorpoint.app/).

Download the plugin from Fab, and then enable the plugin in the UE Plugin window.

![Anchorpoint on Fab](https://dev.epicgames.com/community/api/documentation/image/6e897f4e-c4ea-400b-a723-e58f3eb00f85)

_Anchorpoint on Fab._

![Anchorpoint plugin in UE](https://dev.epicgames.com/community/api/documentation/image/5f953329-981e-471b-bf2e-ed2d1fa2e93e)

_Anchorpoint plugin in UE._

The UE plugin communicates with the Anchorpoint desktop application over an IPC connection, so you can handle revision control directly in the Unreal Editor. This means you can:

- View locked, modified, and outdated files and actors in the Unreal Editor.
- Check out and lock files exclusively to avoid merge conflicts.
- Commit changes from the Unreal Editor.
- View Blueprint diffs, individual file history, and resolve merge conflicts.
- Pull, revert, and reset project files without closing Unreal Engine.
- Open the Anchorpoint browser from anywhere in the **Content Drawer**.

For more information, visit the following links to the official Anchorpoint documentation:

- [The Unreal Engine plugin.](https://docs.anchorpoint.app/integrations/unreal/)
- [Setting up Git for Unreal Engine projects.](https://docs.anchorpoint.app/git/unreal/)
- [The Anchorpoint official Discord server.](https://discord.com/invite/ZPyPzvx)
