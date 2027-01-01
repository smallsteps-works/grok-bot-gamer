# Informed license choice

Creators may use any resource according to its license. Start by suggesting verified commercial-safe resources (CC0, MIT, Apache-2.0, BSD, Zlib): that is the default suggestion, not a limit on what the creator can choose. When the best fit has conditions, such as attribution, share-alike or copyleft, non-commercial use, a trial period, a paid commercial license, a revenue cap or a territory limit, explain those conditions and let the creator decide.

## 1. Show one simple-words card

Read the actual license for the version you would use, including separate terms for bundled art, audio and model weights, and run the security audit (Protocol 20). Then show one card (Core Principle #0):

- What the resource is good for, and what its license allows and requires, in one or two plain sentences. Include every condition that matters to this creator; if more space is truly needed, this license card may be a little longer than usual.
- The cost or the steps, if known. If the cost is unknown, say so. Never guess a price.
- The closest free, no-strings alternative and what the creator gives up or gains with it. If there is no close alternative, say that.
- **Before the buttons:** a brief side-by-side preview of both options and the pros and cons of each, as described below.
- Four equal choices: **use it and follow its license**, **use the free alternative**, **Start free now, upgrade later**, or **decide later**. For the start-free option, ask about the creator's commercial intent when the license's free terms depend on it, say honestly which free path the game will use now, and explain when any commercial trial actually starts (for some licenses, a trial starts at first commercial-purpose use).

Example for a web game (bracketed previews are placeholders in this template; attach the actual captured images and clips before showing the card):

> **LYGIA gives your game ready-made visual effects.**
> You can use it for free in a personal hobby game with no plan to sell it (or for a qualifying non-commercial organization), or try it for 30 days for commercial use (one 30-day trial per company, starting at first commercial-purpose use). To keep using it commercially, you need its Patron License (by keeping an active qualifying sponsorship or being a listed contributor — it continues only while you qualify, and covers one person at a time for a company) or a permanent commercial license for one version.
> **Cost:** I don't know the current price. Nothing will be bought without your approval.
>
> | | **LYGIA** | **Free alternative: Three.js** |
> |---|---|---|
> | **Your game** | [LYGIA water effect in your game] | [Three.js water effect in your game] |
> | **In motion** | [3-second clip] | [3-second clip] |
> | **Good points** | • Ready-made water effect with fine detail<br>• Quicker to set up for this effect<br>• Free to build with now for a strictly non-commercial game with no plan to sell | • Looks similar and fits your game<br>• Free even if you sell the game<br>• Simple effect that does less drawing work |
> | **Downsides** | • Heavily detailed effects can slow older phones<br>• Selling the game needs a license<br>• If the license ends, I'd switch this effect | • Some details look a little different<br>• Building a closer match takes more work<br>• I'd need to test and maintain our own version |
> | **Things to know** | Keep both applicable license texts with the game. I haven't measured how fast either version runs on your phone. | Keep the Three.js license notice with the game. |
>
> **Start free now, upgrade later:** Are you building this strictly for fun with no plan to sell it, or might you sell or monetize it later? Because LYGIA's free personal use doesn't cover a game with an anticipated commercial use, building with LYGIA on a game you plan or might sell would start its 30-day commercial trial right away. If you might sell it, I'll start with the free Three.js effect in one place so no trial starts until you choose to try or license LYGIA. If it's strictly non-commercial with no plan to sell, I can start with LYGIA under its free terms and keep it in one place in case your plans change.
>
> Which would you like?
> - **Use LYGIA and follow its license**
> - **Use the free alternative**
> - **Start free now, upgrade later**
> - **Decide later**

Adapt every point to what you actually see and measure in the creator's game. Don't copy a sample's claims into a real card without checking them.

Be honest and neutral. Don't push the creator toward or away from any option, and never hide a license condition. If the resource failed its security audit, hasn't been checked, or has no license or an unclear license, say so in plain words, for example: *"I couldn't find a license for this, so I can't tell whether we're allowed to use it."* or *"This didn't pass my safety check."* Don't present such a resource as a verified option. It can become one after the license is confirmed or the safety problem is resolved (Protocols 3 and 20).

### Show the differences before the choice buttons

Before showing the choice buttons, put a brief side-by-side preview of the licensed resource and the free alternative on the same card. Use the creator's own game, with its camera, scene and art, whenever feasible. If there is no game yet or the scene can't be copied, use a tiny neutral scene and label both previews *"Sample scene, not your game."*

1. Start with a **pair of screenshots**.
2. If movement matters, add a **3-second clip** of each option.
3. For interactive items, offer a **tiny playable test scene** for each option, with the same controls and a one-tap way to switch. For audio, play equally short clips at the same volume.

**Pros and cons.** For each option, show **2–4 short pros and 2–4 short cons** in plain words. Cover look, performance, setup effort, cost and obligations, and risk across the comparison; combine related points to keep the card small. Base performance notes on a measurement or a clear observation, and say when something hasn't been tested. If a side has no real drawback, don't invent one; say that you found none.

**Fair and safe.** Use the same scene, camera, lighting, resolution, quality settings, device, animation time and input for both options. Display both at the same size with plain labels. Change only the option being compared. Don't polish one preview and leave the other rough, and don't use highlighted buttons or wording that pushes either side.

Run the license and security checks first. Don't execute a resource with a failed security check, an unfinished security check or an unclear license just to make a preview; show the unavailable message instead. Respect license limits on previews and trials: if a license doesn't allow free evaluation for a planned commercial game, don't run the licensed resource just to capture a preview without asking the creator first (otherwise you could start their commercial trial early); show an unavailable notice or an official sample labeled as an illustration instead. Work in a private copy or temporary test scene, never publish test scenes, and leave the creator's game unchanged. Reuse installed capture tools and set a short timeout (about 60 seconds per option). Close anything you started afterwards.

**If a preview can't be made**, put a plain message in that option's place: *"I couldn't make a preview of this option because your game editor isn't open."* Still show the other real preview if there is one, and remind the creator that a missing preview doesn't mean that option is worse. If there is no free alternative, say so. Never fake a preview or use an unrelated image. If an illustration would help, label it directly on the card, in plain words: *"Illustration only — this is not a picture of this option in your game."*

Save previews in the game project under `choice-previews/<resource-id>/`. Keep these files as the record of what was shown; use a new subfolder for fresh previews. Exclude the preview folder from the published game, because it may contain the option the creator didn't choose. Reuse cached previews only while the game scene, resource versions and settings are unchanged, except when a later commercial decision requires fresh previews.

#### Roblox Studio test place

1. Save a private local copy of the game as a test place and open that copy in Studio. Don't publish it. Add both options as separate root objects inside the test scene, or use one shared module that switches between them.
2. With Studio MCP `execute_luau` (passing the required `datamodel_type`, such as `Edit` or `Client`), set the camera to the creator's usual game view and hide debug overlays. Use the actual camera position and target from that game:
   ```lua
   local camera = workspace.CurrentCamera
   camera.CameraType = Enum.CameraType.Scriptable
   camera.FieldOfView = 70
   camera.CFrame = CFrame.lookAt(cameraPosition, cameraTarget)
   ```
3. Show the licensed option, let assets load, and call MCP `screen_capture`, passing the same camera position and look-at target on both captures. Check the connected tool's own input names. Save the returned image as `choice-previews/<resource-id>/licensed.png`. Switch to the free alternative and repeat, saving `free.png`. Check `get_console_output` for errors.
4. For motion, use `start_stop_play` and the video-recording mode of `screen_capture` during the playtest; keep about 3 seconds starting at the same action. To reset particles and animation, restart the playtest for the second option with the same camera. For interactive items, let the creator play the private test place and switch options with one toggle.
5. If MCP isn't connected or the client can't save the returned image, capture only the Studio game viewport using an already installed screen-capture tool, crop both captures to the same rectangle, and save them into the project. Use the same viewport rectangle for a manual 3-second recording.
6. Stop the playtest and close the test copy. **Sources:** [Roblox Studio MCP documentation](https://create.roblox.com/docs/studio/mcp) (official docs) and [Roblox toolchain notes](../engines/roblox/TOOLCHAIN_AND_MCP.md).

#### Web, Three.js and Babylon.js

Reuse the project's Playwright setup (see [web playbook](../engines/webgl/PLAYBOOK.md)). Serve a temporary preview page from the local dev server, bound to localhost, with one option switch such as `?option=licensed` or `?option=free`. Have the page load the creator's scene, reset to the same camera and random seed, and set `window.previewReady = true` after assets load and the first frames render. Pause the game's automatic `requestAnimationFrame` loop in preview mode and expose `window.renderPreviewAt(seconds)`, which draws that exact animation time without a live loop overwriting the frame. In Three.js, call `renderer.render(scene, camera)`; in Babylon.js, call `scene.render()`. Set Three.js `preserveDrawingBuffer: true` on this preview renderer if the page itself reads the canvas.

Save this temporary script in the game project and run it from the project folder with `node choice-previews/capture.cjs`. Adjust the local address to the running dev server.

```javascript
const { chromium } = require("playwright");
const fs = require("fs");
const { execFileSync } = require("child_process");

(async () => {
  const dir = "choice-previews/lygia";
  const clips = process.argv.includes("--clips");
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  try {
    for (const option of ["licensed", "free"]) {
      const context = await browser.newContext({
        viewport: { width: 960, height: 540 }, deviceScaleFactor: 1
      });
      const page = await context.newPage();
      page.setDefaultTimeout(60000);
      const errors = [];
      page.on("pageerror", e => errors.push(String(e)));
      await page.goto("http://127.0.0.1:4173/preview.html?option=" + option);
      await page.waitForFunction(() => window.previewReady === true);
      const canvas = page.locator("canvas").first();
      await page.evaluate(() => window.renderPreviewAt(1));
      await canvas.screenshot({ path: dir + "/" + option + ".png" });

      if (clips) {
        const frames = dir + "/" + option + "-frames";
        fs.mkdirSync(frames, { recursive: true });
        for (let frame = 0; frame < 90; frame++) {
          await page.evaluate(t => window.renderPreviewAt(t), 1 + frame / 30);
          await canvas.screenshot({
            path: frames + "/" + String(frame).padStart(3, "0") + ".png"
          });
        }
        execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", "30",
          "-i", frames + "/%03d.png", "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
          "-c:v", "libx264", "-pix_fmt", "yuv420p",
          dir + "/" + option + ".mp4"]);
        fs.rmSync(frames, { recursive: true, force: true });
      }
      await context.close();
      if (errors.length) throw new Error(option + ": " + errors.join("; "));
    }
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
```

Run with `--clips` only when motion matters. If FFmpeg isn't installed, Playwright can record video instead: set `recordVideo` on each browser context, play the same three seconds for both options, close the context, and trim the loading time from both clips. If Playwright isn't installed and you only need a still, headless Chrome or Chromium also works when the page renders at a fixed time:

On GPU-less Linux machines, if headless Chromium fails to create a WebGL context, launch it with `args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]`.

```bash
mkdir -p choice-previews/lygia
google-chrome --headless=new --window-size=960,540 --virtual-time-budget=5000 --screenshot=choice-previews/lygia/licensed.png "http://127.0.0.1:4173/preview.html?option=licensed"
```
Chrome saves the screenshot in the current folder when given a relative path; check that the file exists. For interactive items, reuse the same preview page with a toggle and open it locally for the creator. **Sources:** [Playwright screenshots](https://playwright.dev/docs/screenshots) and [Playwright videos](https://playwright.dev/docs/videos) (official docs).

#### Godot

Use Godot 4 with a rendering display. **Don't use `--headless` for pictures**: it uses the dummy renderer. On Linux without a display, prefix the commands with `xvfb-run -a`.

Make a private copy of the creator's scene and add a temporary capture script to its root. The script reads the option after `--`, switches the one shared module or material, and saves a screenshot:

```gdscript
extends Node

func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    var option := "licensed"
    if args.size() > 0 and args[0] == "free":
        option = "free"
    # choice_preview_select is a method on this scene that switches the option.
    call("choice_preview_select", option)
    for i in range(30):
        await RenderingServer.frame_post_draw
    var output := ProjectSettings.globalize_path("res://choice-previews/lygia/" + option + ".png")
    DirAccess.make_dir_recursive_absolute(output.get_base_dir())
    var err := get_viewport().get_texture().get_image().save_png(output)
    get_tree().quit(0 if err == OK else 1)
```

Define `choice_preview_select` in the same script (or attach the capture code to the existing root script) so it changes only the option. Set the same camera and fixed random seed for both. Run from the Godot project folder:

```bash
godot --path . --resolution 960x540 res://choice-previews/lygia/preview.tscn -- licensed
godot --path . --resolution 960x540 res://choice-previews/lygia/preview.tscn -- free
```

For a clip, remove the script's early quit for that run (or use a separate copy of the script), create the output folders, and use Movie Maker:
```bash
godot --path . --resolution 960x540 --write-movie choice-previews/lygia/licensed.avi --fixed-fps 30 --quit-after 90 res://choice-previews/lygia/preview.tscn -- licensed
```
Convert to MP4 with FFmpeg if the chat can't play AVI. An already connected Godot editor tool can take the same viewport screenshot. For interactive items, run the private test scene with a toggle. Remove temporary capture scripts from the real game afterwards. **Sources:** [Godot Movie Maker](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html), [Godot command line](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) and [Godot Viewport](https://docs.godotengine.org/en/stable/classes/class_viewport.html) (official docs).

#### Unity

Save a private copy of the creator's scene as `Assets/ChoicePreview/Preview.unity`. Put the two options in root objects named `LicensedOption` and `FreeOption`, with everything else shared, including the main camera. Add this reusable editor script as `Assets/Editor/ChoicePreview.cs`:

```csharp
using System;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;

public static class ChoicePreview
{
    [MenuItem("Tools/Capture Choice Previews")]
    public static void Capture()
    {
        int exitCode = 0;
        try
        {
            var scene = EditorSceneManager.OpenScene("Assets/ChoicePreview/Preview.unity");
            var camera = Camera.main;
            GameObject licensed = null, free = null;
            foreach (var root in scene.GetRootGameObjects())
            {
                if (root.name == "LicensedOption") licensed = root;
                if (root.name == "FreeOption") free = root;
            }
            if (camera == null || licensed == null || free == null)
                throw new Exception("Preview camera or option is missing.");
            Directory.CreateDirectory("choice-previews/lygia");
            licensed.SetActive(true);
            free.SetActive(false);
            Save(camera, "choice-previews/lygia/licensed.png");
            licensed.SetActive(false);
            free.SetActive(true);
            Save(camera, "choice-previews/lygia/free.png");
        }
        catch (Exception e)
        {
            Debug.LogException(e);
            exitCode = 1;
        }
        if (Application.isBatchMode) EditorApplication.Exit(exitCode);
    }

    static void Save(Camera camera, string path)
    {
        var target = new RenderTexture(960, 540, 24);
        var previousTarget = camera.targetTexture;
        var previousActive = RenderTexture.active;
        var image = new Texture2D(960, 540, TextureFormat.RGB24, false);
        try
        {
            var request = new RenderPipeline.StandardRequest();
            if (GraphicsSettings.currentRenderPipeline != null && RenderPipeline.SupportsRenderRequest(camera, request))
            {
                request.destination = target;
                RenderPipeline.SubmitRenderRequest(camera, request);
            }
            else
            {
                camera.targetTexture = target;
                camera.Render();
            }
            RenderTexture.active = target;
            image.ReadPixels(new Rect(0, 0, 960, 540), 0, 0);
            image.Apply();
            File.WriteAllBytes(path, image.EncodeToPNG());
        }
        finally
        {
            camera.targetTexture = previousTarget;
            RenderTexture.active = previousActive;
            UnityEngine.Object.DestroyImmediate(image);
            target.Release();
            UnityEngine.Object.DestroyImmediate(target);
        }
    }
}
```

Save any open scenes first. In an open editor, use **Tools → Capture Choice Previews**. With the project closed in the editor, run:
```bash
Unity -batchmode -projectPath . -executeMethod ChoicePreview.Capture -logFile choice-previews-unity.log
```
Don't add `-nographics`, which disables rendering. The script exits by itself. Older Unity versions without `RenderPipeline.SubmitRenderRequest` can use the `camera.Render()` branch only.

For motion, enter Play Mode on the private scene. If Unity Recorder is already installed, record 3 seconds of the Game view for each option. Otherwise, use a temporary coroutine that waits for `WaitForEndOfFrame` and renders the same camera into a texture for 90 frames at `Time.captureFramerate = 30`, restarting the scene for the second option. Restore `Time.captureFramerate` to 0 and encode both sets of frames with FFmpeg. For interactive items, open the private scene in Play Mode with a toggle. Keep `Assets/ChoicePreview` out of the build scene list and remove preview assets from the release. **Sources:** [Unity command-line arguments](https://docs.unity3d.com/Manual/command-line-arguments.html), [Unity RenderPipeline.SubmitRenderRequest](https://docs.unity3d.com/ScriptReference/Rendering.RenderPipeline.SubmitRenderRequest.html) and [Unity ScreenCapture](https://docs.unity3d.com/ScriptReference/ScreenCapture.CaptureScreenshot.html) (official docs).

Before attaching any preview, open it and confirm it isn't blank, an error screen or the wrong option. If the capture failed, retry once or show the unavailable message.

## 2. Record the choice

Before adding the resource, write the creator's choice to the game project file `LICENSE_CHOICES.json`, and add the resource to the Asset Ledger (Protocol 3). Record all four kinds of choice. If the creator decides later, don't add the resource; use a placeholder if needed and offer the card again only when the creator brings it up or wants to release something that needs it. If they choose the free alternative, keep the usual notices of that alternative.

For a resource the creator chooses, record:

- the source, version or pinned commit, license name and where the license text was read;
- the choice, its date, and the cost or steps explained to the creator;
- the previews actually shown, in `previews_shown`, for every kind of choice;
- each obligation: exact attribution text, notices, sharing or source requirements, revenue or territory limits;
- for a trial, the start date, length and a reminder to buy or otherwise get permission before a commercial release;
- later, whether each obligation is met, with evidence.

Don't record receipts, payment details or personal information. Choosing a paid resource is not approval to spend money: buying anything still needs separate approval (Protocol 13). The creator can change their choice at any time; update the record and keep the earlier choice in the project's private work log.

Example record:

```json
{
  "schema_version": 1,
  "resources": [
    {
      "id": "lygia",
      "name": "LYGIA",
      "source_url": "https://github.com/patriciogonzalezvivo/lygia",
      "version": "<pinned version or commit>",
      "license": "Prosperity Public License 3.0.0",
      "license_status": "verified",
      "security_status": "unverified",
      "choice": "use",
      "chosen_on": "2027-01-01",
      "cost": "Current price unknown; keep an active sponsorship or contribute for the Patron License, or buy a permanent license for one version",
      "present_in_release": true,
      "reminder": "Get a commercial license before a commercial release",
      "obligations": [
        {
          "type": "commercial_license",
          "applies_to": "commercial",
          "description": "A commercial release needs the Patron License or a commercial license for this version.",
          "trial_start": "2027-01-01",
          "trial_days": 30,
          "permission": null
        },
        {
          "type": "notice",
          "applies_to": "always",
          "description": "Include the Prosperity Public License text (and the Patron License text too if using the Patron License) plus the contributor and source lines with every copy.",
          "met": false,
          "evidence": ""
        }
      ],
      "previews_shown": [
        {
          "option": "licensed",
          "kind": "screenshot",
          "status": "shown",
          "path": "choice-previews/lygia/licensed.png"
        },
        {
          "option": "free_alternative",
          "kind": "screenshot",
          "status": "shown",
          "path": "choice-previews/lygia/free.png"
        },
        {
          "option": "licensed",
          "kind": "clip",
          "status": "shown",
          "path": "choice-previews/lygia/licensed.mp4"
        },
        {
          "option": "free_alternative",
          "kind": "clip",
          "status": "shown",
          "path": "choice-previews/lygia/free.mp4"
        }
      ]
    }
  ]
}
```

Fill in the real values before release. `choice` is `use`, `free_alternative`, `start_free_upgrade_later` or `decide_later`. `license_status` is `verified`, `unclear` or `none`. `security_status` is `clean`, `caution`, `failed` or `unverified`.

### Recording previews

Each `previews_shown` entry has an `option`: `licensed` or `free_alternative`; a `kind`: `screenshot`, `clip`, `playable` or `audio`; and a `status`. Record only what the card actually showed.

- `shown`: include `path`, relative to the folder containing `LICENSE_CHOICES.json`, using forward slashes. For a playable scene, record its entry file.
- `unavailable`: include a plain `reason` and no path.
- `illustrative`: include `path`, `reason` and the `label` shown to the creator.

Confirm the files exist before saving. Absolute paths, web addresses and paths that leave the project, including through links, are rejected. Keep the preview files for later reference. These are optional additions to schema version 1: older records without previews still pass the release check, and you don't need to invent a history for them. Add previews whenever a new choice is made or an old choice is changed.

## Starting free and upgrading later

When the creator chooses **Start free now, upgrade later**, ask about their commercial intent first whenever the license's free terms depend on it (for example: strictly non-commercial with no plan to sell, might sell or monetize later, or building for work/sale). Use the licensed resource under its free terms only if the license actually allows the creator's current use and intent; otherwise, start with the free alternative. Tell the creator which path you chose and why.

Check the actual license carefully. For example, LYGIA's [Prosperity Public License 3.0.0](https://raw.githubusercontent.com/patriciogonzalezvivo/lygia/main/LICENSE.md) allows free personal use only *"without any anticipated commercial application"* (or for qualifying non-commercial organizations such as charities, schools, public research bodies, or government), and its 30-day commercial trial (one trial per company) starts at first commercial-purpose use. If the creator plans or thinks they might sell the game, building with LYGIA right now would start that 30-day trial immediately — so **Start free now, upgrade later** must start with the **free alternative** behind one swap point instead.

Put the whole feature behind **one module or one shared material**. Every other part of the game uses that single swap point, so switching later changes only that module or material. Keep unused licensed files out of the release. Search for direct uses before finishing, and fix any that bypass the swap point.

Add `upgrade_plan` to the resource record:

```json
{
  "starting_with": "free_alternative",
  "commercial_intent": "possible",
  "free_allows_anticipated_commercial": false,
  "free_use_terms": "Start with the MIT Three.js water shader because the creator might sell the game and Prosperity 3.0.0 personal use excludes anticipated commercial applications.",
  "swap_point": "src/effects/water.js",
  "what_to_switch": "Switch the water effect between LYGIA shaders and the Three.js water shader; other files use only this module.",
  "free_alternative": "Three.js water shader (MIT), keeping the Three.js license notice",
  "trial_terms": "30 days for commercial use; one trial per company. Starts at first use for a commercial purpose (including building a game with an anticipated commercial application).",
  "trial_days": 30,
  "trial_start": null,
  "commercial_terms": "Active Patron License through qualifying sponsorship or contribution (lasts while you qualify; one seat at a time for a legal entity), or a permanent commercial license for one version.",
  "decision": "pending"
}
```

`starting_with` is `licensed_free` or `free_alternative`. Record `commercial_intent` (`none`, `possible` or `planned`) and `free_allows_anticipated_commercial` (`true` or `false`) when the license's free terms depend on commercial intent; if `free_allows_anticipated_commercial` is `false` and commercial use is `possible` or `planned`, the release check blocks `starting_with: "licensed_free"` while `decision` is `pending`. `swap_point` is the project-relative file for the module or material; for a Roblox place, use the synced script's path or a relative identifier for the Studio instance, such as `ReplicatedStorage/EffectChoice`. If there is no trial, set `trial_days` to `null` and say so in `trial_terms`. Leave `trial_start` as `null` both here and in the license obligations. Keep the usual notices for whichever path is used.

When the creator marks the game for commercial release, set the top-level `marked_for_commercial_release` to `true`. If the release check sees a commercial build, it also detects any pending plan. In either case, **commercial release stays blocked until the creator decides**. If the creator goes back to keeping the game non-commercial, change the flag back only with their agreement.

Make fresh previews of the current game and show one card with three choices:
- **Start the trial** — only if the license offers one.
- **Buy or sponsor** — state the current cost or say it is unknown; buying still needs separate approval.
- **Stay free** — switch to the free alternative.

In `upgrade_plan`, set `decision` to `start_trial`, `buy_or_sponsor` or `stay_free`, set `decided_on` to that date, and save the fresh previews in `decision_previews_shown` with `decision_previews_made_on` set to the same date. Keep the original previews.

- **Start the trial:** set both trial start fields to the decision date. A trial allows testing, but a commercial release still needs the commercial license. Don't restart a previous trial; if one already started, explain how much of it remains before the creator chooses.
- **Buy or sponsor:** record permission in the commercial license obligation. If the creator buys without a trial, leave the trial start empty.
- **Stay free:** switch the shared module or material to the free alternative, remove the licensed resource from the build, set `present_in_release` to `false`, and record the alternative in the Asset Ledger.

If the creator previously started a trial and then buys or switches to the free alternative, keep the original trial start date in the record.

## Team-size license tiers

For a resource whose free license depends on team size or organization type, record top-level `team_size` (a number) and `org_type` (`individual`, `for_profit` or `nonprofit`). Record counts only, never names. Add `size_tiers` to that resource, using the thresholds in its actual license:

```json
{
  "schema_version": 1,
  "team_size": 3,
  "org_type": "for_profit",
  "resources": [
    {
      "id": "remotion",
      "name": "Remotion",
      "size_tiers": [
        {
          "org_types": ["for_profit"],
          "free_up_to_team_size": 3,
          "description": "A larger for-profit organization needs a Remotion company license."
        }
      ]
    }
  ]
}
```

This shortened example shows only the tier fields; keep the usual resource fields too. For licenses like Remotion, record the **whole organization's total headcount** in `team_size` (not just the people working on the game or using the tool). Remotion is free for individuals, for-profit organizations with up to 3 employees, qualifying non-profits, and non-commercial evaluation ([Remotion License](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md) and [Remotion license FAQ](https://www.remotion.dev/docs/license-pricing-compliance/faq), official docs — note that government entities, educational institutions, commercial subsidiaries, trade associations and commercially focused organizations need written permission). When the recorded team size goes above a matching threshold, the release check gives a plain heads-up and doesn't block shipping for that reason alone. If the team details needed for a recorded tier are missing, it also gives a heads-up.

## 3. Check once at release

Before publishing or updating a public game, compare the release contents, including the Asset Ledger, with `LICENSE_CHOICES.json`. Add any missing resource and set `present_in_release` from what the build actually contains. Then run:

```bash
python3 gaming-reference/grok-bot-gamer/scripts/license_release_check.py LICENSE_CHOICES.json --release commercial
```

Use `--release noncommercial` only when the release is non-commercial under each recorded license. Sales, ads and in-game purchases usually make a game commercial; check the license's own definition. Recheck revenue caps against the current amount.

Obligation types are `commercial_license`, `attribution`, `notice`, `share_alike`, `copyleft`, `revenue_cap`, `territory`, `redistribution` and `other`. Each `applies_to` is `always`, `commercial` or `noncommercial`. No-obligation public-domain dedications (`CC0`, `CC0-1.0`, `Unlicense`, `0BSD`) may use an empty `"obligations": []` list.

- A `commercial_license` obligation needs a `permission` object for the releases it covers: `{"type": "purchased", "date": "2027-01-10", "version": "<same version as the resource>", "evidence": "Creator confirmed the purchase"}`. The type can also be `patron` or `written_permission`. A trial resource in a commercial build blocks shipping without this record, even while the trial is still running. Use the same type for non-commercial licenses: the resource can ship in a commercial game only after separate permission is recorded.
- Other obligations need `"met": true` and `"evidence"`. An attribution obligation also needs the exact credit in `"text"`. Optionally set `"file"` to a path relative to the project folder; the check then confirms that file contains `"text"`. For a copyleft or share-alike obligation, record how the required source or shared license was provided.
- A `revenue_cap` obligation can add numeric `"limit"` and `"current"` values. Going over the limit blocks shipping unless a matching `permission` is recorded.

The check blocks shipping while an obligation is unmet. It informs the creator; it doesn't nag. Run it silently, say nothing extra when it passes, and don't send repeated reminders during development. If it fails, show one calm card that explains what's missing in plain words, with the options to complete that step, switch resources, or release later.

When upgrading an existing game, don't delete or replace anything automatically. If the project already uses conditional resources, add their records and ask the creator with a card before changing them.
