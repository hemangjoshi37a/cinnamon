<div align="center">

<img src="docs/art/banner.svg" alt="Cinnamon applet improvements: sound, calendar, drives, menu, window list, power" width="100%">

<img src="docs/art/t-cinnamon.svg" alt="Cinnamon 6.6" height="30">&nbsp;
<img src="docs/art/t-x11.svg" alt="X11" height="30">&nbsp;
<img src="docs/art/t-fixes.svg" alt="6 fixes" height="30">&nbsp;
<a href="../COPYING"><img src="docs/art/t-gpl.svg" alt="GPL-2.0" height="30"></a>

**Six small fixes for applets that come with Cinnamon.** Each one solves a problem people have reported, changes
only a few lines, and keeps everything else working as before. Every fix is shown below before and after, recorded
in a stock Cinnamon 6.6 session.

<a href="#try"><img src="docs/art/b-try.svg" alt="Try them" height="42"></a>&nbsp;&nbsp;
<a href="#summary"><img src="docs/art/b-summary.svg" alt="Summary" height="42"></a>&nbsp;&nbsp;
<a href="#more"><img src="docs/art/b-spices.svg" alt="More applets" height="42"></a>

</div>

This folder lives on the `applet-improvements` branch of this fork. The branch is upstream `master` plus the five
commits listed below, so it can be built and used as one preview. The `patches/` folder has the same fixes made for
the applets in Cinnamon 6.6, plus the power applet fix, which is for 6.6 only.

<a id="summary"></a>
<img src="docs/art/h-summary.svg" alt="Six fixes at a glance" width="100%">

| | Applet | What it fixes | Status |
| :---: | --- | --- | --- |
| <img src="docs/art/i-sound.svg" width="36" alt=""> | [Sound](#sound) `sound@cinnamon.org` | With album art as the icon, muting doesn't show on the panel | On this branch ([918231404](https://github.com/hemangjoshi37a/cinnamon/commit/918231404d0fad41d59d0cd56d8ccc817d0401f1)), 6.6 patch |
| <img src="docs/art/i-calendar.svg" width="36" alt=""> | [Calendar](#calendar) `calendar@cinnamon.org` | The calendar can't be used with the keyboard | On this branch ([aa8aa1978](https://github.com/hemangjoshi37a/cinnamon/commit/aa8aa1978017da1f7f5799861b3f5dd66ae68ebc)), 6.6 patch |
| <img src="docs/art/i-drive.svg" width="36" alt=""> | [Removable drives](#drives) `removable-drives@cinnamon.org` | Removed or reloaded copies keep rebuilding their menu | On this branch ([ffb51ffad](https://github.com/hemangjoshi37a/cinnamon/commit/ffb51ffad6ff03d4e063e50aeae1efec200c792f)), 6.6 patch |
| <img src="docs/art/i-menu.svg" width="36" alt=""> | [Menu](#menu) `menu@cinnamon.org` | The app list won't scroll while the pointer is on a context menu | On this branch ([af95eab8d](https://github.com/hemangjoshi37a/cinnamon/commit/af95eab8d5df934fdcafafa1541d5e0580af1337)), 6.6 patch |
| <img src="docs/art/i-windows.svg" width="36" alt=""> | [Window list](#windows) `grouped-window-list@cinnamon.org` | A window with a modal dialog can't be minimized or restored from the panel | On this branch ([d920d3b55](https://github.com/hemangjoshi37a/cinnamon/commit/d920d3b55b5f86e426d97c553197539bc52f359c)), 6.6 patch |
| <img src="docs/art/i-power.svg" width="36" alt=""> | [Power](#power) `power@cinnamon.org` | Every csd-power update rebuilds the device list | 6.6 patch only |

<a id="sound"></a>
<img src="docs/art/h-sound.svg" alt="Sound: muted stays muted" width="100%">

**What was wrong.** With *Show album art as icon* turned on, the panel icon goes back to the album art each time
the player reports a new track or status, even while the output is muted. So nothing on the panel tells you the
sound is off. Fixes the problem in issue [#12787](https://github.com/linuxmint/cinnamon/issues/12787).

<img src="docs/sound.webp" alt="Before: after muting, the next track brings the album art back. After: the muted icon stays." width="100%">

**What changed.** The applet already kept the muted icon after a volume change. Now it also keeps it when the
player updates its icon while the output is muted. Unmuting shows the volume icon and then, after three seconds,
the album art again, as before.

```diff
-            if (source === "output") {
+            if (source === "output" || (this._output && this._output.is_muted)) {
```

**How it was tested.** A nested Cinnamon 6.6 session with PipeWire and a null sink, and a small test player that
sends album art. Muted with a middle click on the icon, then made the player send new tracks: the muted icon stayed.
Unmuting and muting again behaved as before. No JS errors.

<a id="calendar"></a>
<img src="docs/art/h-calendar.svg" alt="Calendar: use the keyboard" width="100%">

**What was wrong.** The calendar in the clock's menu could only be used with the mouse. Fixes the problem in issue
[#11575](https://github.com/linuxmint/cinnamon/issues/11575).

<img src="docs/art/keys.svg" alt="Left and Right: a day. Up and Down: a week. Page Up and Page Down: a month. Home: today." width="100%">

<table>
<tr>
<td width="55%" valign="top"><img src="docs/calendar.webp" alt="Before: the keys do nothing. After: the selected day moves with each key." width="100%"></td>
<td valign="top">

**What changed.** When the menu opens (by click or <kbd>Super</kbd>+<kbd>C</kbd>), the calendar takes the key focus:

- <kbd>←</kbd> <kbd>→</kbd> a day (swapped for right-to-left languages)
- <kbd>↑</kbd> <kbd>↓</kbd> a week
- <kbd>Page Up</kbd> <kbd>Page Down</kbd> a month
- <kbd>Home</kbd> today

Moving uses the calendar's own `setDate()`, so the event list and the header follow as they do on a click.
Other keys work as before: <kbd>Esc</kbd> closes the menu and <kbd>Tab</kbd> goes to *Date and Time Settings*.

**How it was tested.** Keys sent with xdotool in a nested session. Right ×2, Down ×3, Page Down, Left, Up went
6 Dec → 7 → 8 → 15 → 22 → 29 Dec → 29 Jan → 28 Jan → 21 Jan, and Home went back to today. No JS errors.

</td>
</tr>
</table>

```js
        case Clutter.KEY_Up:
        case Clutter.KEY_KP_Up:
            days = -7;
            break;
        ...
        case Clutter.KEY_Home:
        case Clutter.KEY_KP_Home:
            this.setDate(new Date(), false);
            return Clutter.EVENT_STOP;
```

<a id="drives"></a>
<img src="docs/art/h-drives.svg" alt="Removable drives: no leftovers" width="100%">

**What was wrong.** The applet listens to `panel-edit-mode` and to the places manager's `mounts-updated`, but never
let go of them. Each time it was removed or reloaded, the old copy stayed alive and rebuilt its unused menu on every
mount change.

<img src="docs/art/drives.svg" alt="Before: one mount change reaches five copies of the applet. After: only the live applet; the others are disconnected." width="100%">

**What changed.** The two handler ids are kept and disconnected when the applet is removed, like the other applets do.

```diff
-        Main.placesManager.connect('mounts-updated', Lang.bind(this, this._update));
+        this._mountsUpdatedId = Main.placesManager.connect('mounts-updated', Lang.bind(this, this._update));
 ...
+    on_applet_removed_from_panel() {
+        global.settings.disconnect(this._panelEditModeId);
+        Main.placesManager.disconnect(this._mountsUpdatedId);
+    }
```

**How it was tested.** In a nested session, counted how many times `getMounts()` ran for one `mounts-updated`.
Before: 5 after three reloads and one removal (the numbers in the picture). After: 1, and none once the applet was
removed. A (simulated) removable mount still shows the applet and its menu entry, and panel edit mode still shows and
hides it.

<a id="menu"></a>
<img src="docs/art/h-menu.svg" alt="Menu: scroll over a context menu" width="100%">

**What was wrong.** With an app's context menu open, the wheel did nothing while the pointer was on that context
menu, and with long context menus the pointer is often there. Fixes the problem in issue
[#13813](https://github.com/linuxmint/cinnamon/issues/13813).

<img src="docs/menu.webp" alt="Before: the wheel over the context menu does nothing. After: the application list scrolls." width="100%">

**What changed.** The context menu is a scroll view of its own and kept every wheel event, even though it never
shows a scroll bar. It now passes them on to the application list. Nothing else about it changes.

```diff
+            // The context menu is a scroll view of its own. Let it pass scroll events on
+            // to the applications box, so the list can be scrolled with the pointer over it.
+            menu.actor.set_mouse_scrolling(false);
```

**How it was tested.** Opened the menu and an app's context menu with the pointer, put the pointer on the context
menu and sent wheel clicks. Before: the list stayed put. After: it scrolled (scroll position 0 → 584 in the demo).
No JS errors.

<a id="windows"></a>
<img src="docs/art/h-windows.svg" alt="Window list: dialogs don't block it" width="100%">

**What was wrong.** A click on a taskbar button minimizes the window if it has the focus and brings it back
otherwise. For a window with a modal dialog this went wrong. Fixes the problem in issue
[#12580](https://github.com/linuxmint/cinnamon/issues/12580):

- *Attach dialog windows to the parent window* on: the first click minimized the window, and every later click
  tried to minimize it again, so it could not be brought back from the panel.
- That setting off: the dialog has the focus, so a click could never minimize the window.

<img src="docs/window-list.webp" alt="Before: after one click the window stays minimized. After: clicks restore and minimize it in turn." width="100%">

**What changed.** The click uses `getFocusState()`, which the applet already uses to style the button. It is false
for a minimized window and true when the window's dialog has the focus. The *Cycle windows* click action uses the
same check.

```diff
-            if (win.appears_focused) {
+            if (getFocusState(win)) {
                 win.minimize();
```

**How it was tested.** A small GTK window with a modal dialog, clicked from the panel with xdotool, with the
setting on and off. Before: stuck minimized (on) or never minimized (off). After: clicks restore and minimize in
turn, and the dialog comes back with its window. An ordinary window toggles as before. No JS errors.

<a id="power"></a>
<img src="docs/art/h-power.svg" alt="Power: keep the device list" width="100%">

**What was wrong.** csd-power can send several updates a second, for example while a wireless mouse reports its
battery. Each update destroyed and rebuilt every device row in the menu, even when nothing had changed. This
wasted CPU and memory. Fixes the problem in issues [#14026](https://github.com/linuxmint/cinnamon/issues/14026)
and [#14068](https://github.com/linuxmint/cinnamon/issues/14068). This fix is for Cinnamon 6.6:
[`patches/power@cinnamon.org.patch`](patches/power@cinnamon.org.patch).

<img src="docs/power.webp" alt="Before: 100 device rows rebuilt in ten seconds. After: none." width="100%">

**What changed.** The applet remembers the device list it last drew (with the device aliases). The rows are rebuilt
only when that changes, for example when a device comes or goes or its charge changes. The panel label and tooltip
are still updated on every update.

```diff
+                let devicesKey = error ? null : JSON.stringify([result[0], this.aliases]);
+                let rebuild = devicesKey === null || devicesKey !== this._devicesKey;
+                this._devicesKey = devicesKey;
+
+                if (rebuild) {
                     this._deviceItems.forEach(function (i) { i.destroy(); });
                     this._deviceItems = [];
+                }
```

**How it was tested.** A mock csd-power on the nested session bus with two made-up devices (a laptop battery and a
wireless mouse), sending five updates a second. For 50 updates: 100 device rows rebuilt before, 0 after. The menu
shows the same rows as before. No JS errors.

<a id="try"></a>
<img src="docs/art/h-try.svg" alt="Try them" width="100%">

A copy of an applet in `~/.local/share/cinnamon/applets/` is used instead of the one that comes with Cinnamon.
So you can try a fix without touching system files. The patches in [`patches/`](patches) are made for the applets
in **Cinnamon 6.6**:

```bash
U=menu@cinnamon.org        # or sound@, calendar@, removable-drives@, grouped-window-list@, power@cinnamon.org
mkdir -p ~/.local/share/cinnamon/applets
cp -r /usr/share/cinnamon/applets/$U ~/.local/share/cinnamon/applets/
curl -sL https://raw.githubusercontent.com/hemangjoshi37a/cinnamon/applet-improvements/applet-improvements/patches/$U.patch \
  | patch -d ~/.local/share/cinnamon/applets/$U -p1
# reload the applet
dbus-send --session --type=method_call --dest=org.Cinnamon /org/Cinnamon org.Cinnamon.ReloadXlet string:$U string:APPLET
```

To go back, delete the copy and reload again:

```bash
rm -r ~/.local/share/cinnamon/applets/$U
dbus-send --session --type=method_call --dest=org.Cinnamon /org/Cinnamon org.Cinnamon.ReloadXlet string:$U string:APPLET
```

> [!IMPORTANT]
> Delete these copies when you upgrade Cinnamon. While a copy is there, it hides the newer applet that comes
> with the upgrade.

On a newer Cinnamon, build this branch instead: it is current `master` plus the five commits in the summary.

<a id="more"></a>
<img src="docs/art/h-more.svg" alt="More improved applets" width="100%">

Four applets from Cinnamon Spices got the same treatment. Each has its own illustrated README on our fork of
cinnamon-spices-applets:

| Applet | What's new |
| --- | --- |
| [Bing Desktop Wallpaper](https://github.com/hemangjoshi37a/cinnamon-spices-applets/tree/bing-wallpaper-gallery/bing-wallpaper@starcross.dev) `bing-wallpaper@starcross.dev` | Gallery of earlier days, hover preview, slideshow, region |
| [Combined Monitor](https://github.com/hemangjoshi37a/cinnamon-spices-applets/tree/combined-monitor-improvements/combined-monitor@danipin) `combined-monitor@danipin` | Network, disk and GPU, level bars and history graphs that glide, history menu |
| [GPaste Reloaded](https://github.com/hemangjoshi37a/cinnamon-spices-applets/tree/gpaste-reloaded-improvements/gpaste-reloaded@feuerfuchs.eu) `gpaste-reloaded@feuerfuchs.eu` | Search as you type, pinned entries, image previews, keyboard pasting |
| [Weather](https://github.com/hemangjoshi37a/cinnamon-spices-applets/tree/weather-improvements/weather@mockturtl) `weather@mockturtl` | Hour-by-hour graph with temperature and rain, scroll through the hours |

<details>
<summary><b>How the pictures were made</b></summary>

The demos were recorded in a nested Cinnamon 6.6 in Xvfb with its own home folder and settings, driven by real
xdotool pointer and key input, with the stock theme. All data is made up: a test music player, mock power devices and
invented applications. The art is drawn by [`tools/readme_art.py`](tools/readme_art.py) (needs fontTools and the
Ubuntu Sans font).

These changes were written with the help of an AI assistant (Claude Code), then reviewed and tested.

</details>
