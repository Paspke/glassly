<p align="center"><img src="previews/banner.jpg" alt="Glassly, a glass theme for Jellyfin"></p>

<p align="center">
  <a href="https://jellyfin.org"><img alt="Jellyfin 12" src="https://img.shields.io/badge/Jellyfin-12-7a72f2?logo=jellyfin&logoColor=white"></a>
  <a href="https://www.jsdelivr.com/package/gh/Paspke/glassly"><img alt="jsDelivr hits" src="https://img.shields.io/jsdelivr/gh/hm/Paspke/glassly?label=jsDelivr&color=6f7bff"></a>
  <a href="https://github.com/Paspke/glassly/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Paspke/glassly?color=ff7ab8"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-62a8ff"></a>
</p>

# Glassly

A glass theme for the Jellyfin 12 web client. Floating glass bars, menus and player controls on top of calm, full-size artwork, on desktop, phone and TV. One line to install.

**[Try Glassly in the browser](https://awesome-jellyfin.github.io/themes/?gh=Paspke/glassly)** with your choice of colours and corners. It opens in the theme preview of awesome-jellyfin, nothing to install.

## Key features

- **Glass where it belongs.** Bars, menus, dialogs, buttons and the player are made of glass. Your content is not.
- **Real refraction.** In Chromium browsers the edge of the glass bends what is behind it, in plain CSS.
- **Cinematic details pages.** Full-width backdrop, title logo, description and buttons at the bottom left, credits to the right.
- **Rounded cards with smooth hover.** Cards lift and zoom, records slide out of their album sleeve, people are round.
- **Six colour worlds.** Every user picks their own in the Jellyfin settings.
- **Illustrated library covers** for eleven library types, with your library names on them. Prefer your own pictures? There is a [version without covers](#how-to-install-this-theme).
- **Made for plugins too.** The [20 most popular plugins](#plugins) with pages, buttons or windows of their own are styled to match.
- **Ready for the [Theme Switcher](#theme-switcher).** Colour worlds and covers become extras that every user switches on or off.
- **Everything included.** Fonts, icons, logo and covers are inside the one CSS file, nothing else is loaded.
- **Considerate.** Visible keyboard focus, and support for reduced motion, reduced transparency and higher contrast.

## Theme showcase

| Home | Movie |
|---|---|
| ![Home](previews/home.jpg) | ![Movie](previews/movie.jpg) |
| **Library** | **Series** |
| ![Library](previews/library.jpg) | ![Series](previews/series.jpg) |
| **Music** | **Album** |
| ![Music](previews/music.jpg) | ![Album](previews/album.jpg) |
| **Login** | **Settings** |
| ![Login](previews/login.jpg) | ![Settings](previews/settings.jpg) |

**Phone**

![Phone](previews/mobile.jpg)

**Colour worlds**

![Colour worlds](previews/colours.jpg)

**Library covers**

![Library covers](previews/covers.jpg)

**Plugins**

![Plugins](previews/plugins.jpg)

## How to install this theme?

Choose one of the two versions and paste its line into the custom CSS box.

**With library covers** (499 KB): your libraries get the illustrated covers shown above.

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/glassly.css");
```

**Without library covers** (240 KB): your libraries keep the pictures they have in Jellyfin. Everything else is the same.

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/glassly-no-covers.css");
```

- **For everyone on your server:** Dashboard > Branding > Custom CSS code, then save.
- **Only for you:** Settings > Display > Custom CSS code, then save.

Remove other themes first. Reload with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>.

<details>
<summary>Without a CDN</summary>

Copy the whole content of [`theme/glassly.css`](theme/glassly.css) or [`theme/glassly-no-covers.css`](theme/glassly-no-covers.css) into the custom CSS box. Updates are then up to you.
</details>

<details>
<summary>Stay on one version, or get an update right away</summary>

Replace `@main` with a release tag, for example `@v1.3.3`. `@main` follows the latest version, but the CDN needs up to 12 hours and browsers can keep the old file for up to 7 days. If an update does not show up, use the tag of the newest [release](https://github.com/Paspke/glassly/releases) or clear the browser cache.
</details>

### Theme Switcher

With the [Theme Switcher plugin](https://github.com/Paspke/jellyfin-theme-switcher), users click their picture at the top right, open *Themes* and pick Glassly and its extras. The selection itself takes on Glassly's colours and font.

On TVs, in the older layouts and with plugin versions before 1.4, *Themes* is in the Settings instead. Versions before 1.3 show the selection in Jellyfin's own colours.

![Glassly in the Theme Switcher](previews/theme-switcher.jpg)

1. Open Dashboard > Themes, choose *Add theme* and enter this as the import link:

   ```css
   @import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/glassly-no-covers.css");
   ```

2. Under *Extras and preview image*, add the extras you want to offer:

   | Name | Import link |
   |---|---|
   | Library covers | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/library-covers.css");` |
   | Colours: Indigo | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/indigo.css");` |
   | Colours: Ruby | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/ruby.css");` |
   | Colours: Deep Sea | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/deep-sea.css");` |
   | Colours: Neon Rain | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/neon-rain.css");` |
   | Colours: Amber | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/amber.css");` |
   | No refraction | `@import url("https://cdn.jsdelivr.net/gh/Paspke/glassly@main/theme/extras/no-refraction.css");` |

   Turn on *On by default* for *Library covers* if everyone should see them.

3. Save. The preview image is found automatically.

- **One colour at a time.** If several are ticked, the last one in the list wins. With none ticked, the colour follows Settings > Display > Theme as [described below](#1-colour-worlds).
- **Daylight** is only available there, by choosing *Light*. A ticked colour replaces it.
- **Your own changes**, such as a logo, go into the *CSS* field of the theme.
- **The favicon** from step 7 stays the same for all themes.

## How to customise this theme?

Put these below the `@import` line, or into the *CSS* field of the Theme Switcher.

### 1. Colour worlds

Every user chooses under Settings > Display > Theme:

| Jellyfin theme | Colour world |
|---|---|
| Dark | Indigo |
| Light | Daylight |
| Apple TV | Ruby |
| Blue Radiance | Deep Sea |
| Purple Haze | Neon Rain |
| WMC | Amber |

### 2. Your own logo

```css
:root:root {
  --gls-logo: url("https://example.com/my-logo.svg");
  --gls-logo-ratio: 4;        /* width divided by height */
  --gls-logo-size: 2.15rem;   /* height in the header */
}
```

### 3. Shape, blur and motion

```css
:root:root {
  --gls-r-card: 18px;         /* corner radius of cards */
  --gls-r-panel: 26px;        /* corner radius of menus and dialogs */
  --gls-blur: 14px;           /* blur of bars and menus */
  --gls-blur-clear: 3px;      /* blur of the clear glass on top of pictures */
  --gls-lift: 1;              /* cards lift on hover, 0 = off */
  --gls-card-time: 0.7s;      /* length of the card animation, higher = calmer */
}
```

### 4. Turn off refraction

For slow graphics hardware:

```css
:root:root:root { --gls-lens: brightness(1); }
```

### 5. Your own library covers

Anime, manga and comics libraries are recognised by their name or folder. Every cover can be replaced (only in the version with covers):

```css
:root {
  --gls-cover-movies: url("https://example.com/movies.jpg");
}
```

Available: `movies`, `shows`, `anime`, `collections`, `live-tv`, `books`, `manga`, `comics`, `music`, `music-videos`, `playlists`.

### 6. Login background

Dashboard > Branding: turn on the splash screen and upload [`assets/branding/glassly-login.jpg`](assets/branding/glassly-login.jpg), or any other picture.

### 7. Favicon

CSS cannot change the favicon. Two ways, one is enough:

- **Plugin:** install [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector), add a script with the content of [`assets/favicon/glassly-favicon.js`](assets/favicon/glassly-favicon.js) and enable it.
- **Docker:** mount the files as shown in [`docker-compose.example.yml`](assets/favicon/docker-compose.example.yml). This also changes the icon of the installed web app.

### 8. Themed select menus in Firefox

Chromium browsers show the select menus (audio, subtitles, settings) in the theme's look on their own. Firefox does not allow that in CSS. If you want it there too, add [`add-ons/glassly-select-menu.js`](add-ons/glassly-select-menu.js) with the JavaScript Injector plugin.

## Compatibility

| | |
|---|---|
| **Jellyfin** | Made for and tested with 12.4, in the new layout. Versions before 12 are not supported. |
| **Chrome, Edge, other Chromium browsers** | Everything, including refraction. |
| **Firefox** | Everything except refraction, which becomes plain frosted glass. |
| **Safari** | Not tested. |
| **Apps** | Works in apps that show the web client. Native apps like Swiftfin or Jellyfin for Android TV do not load CSS. |
| **Plugins** | 20 plugins are styled to match, see [below](#plugins). |
| **Admin dashboard** | Keeps Jellyfin's own look, including the settings pages of plugins. Jellyfin 12 does not load custom CSS there. |

### Plugins

The plugins with the most GitHub stars that show something in the web client and run on Jellyfin 12:

| Plugin | Styled |
|---|---|
| [Intro Skipper](https://github.com/intro-skipper/intro-skipper) | Skip button, stays above the player controls |
| [Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) | Panel, header buttons, all pages, Seerr windows |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | Rows, labels, top ten |
| [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) | The large picture on the home page |
| [Merge Versions](https://github.com/danieladov/jellyfin-plugin-mergeversions) | Version menu on the details page |
| [InPlayerEpisodePreview](https://github.com/Namo2/InPlayerEpisodePreview) | Episode list in the player |
| [SmartLists](https://github.com/jyourstone/jellyfin-smartlists-plugin) | The page for your own lists |
| [Jellyfin Security (2FA)](https://github.com/ZL154/JellyfinSecurity) | Login buttons, entry in the settings |
| [Lyrics](https://github.com/jellyfin/jellyfin-plugin-lrclib) | Lyrics page |
| [SSO](https://github.com/K0lin/jellyfin-plugin-sso) | Login button |
| [Editor's Choice](https://github.com/lachlandcp/jellyfin-editors-choice-plugin) | Banner on the home page |
| [Custom Tabs](https://github.com/IAmParadox27/jellyfin-plugin-custom-tabs) | Tabs in the header |
| [Plugin Pages](https://github.com/IAmParadox27/jellyfin-plugin-pages) | Entries in the user menu |
| [SeerrFin](https://github.com/varunaditya-plus/SeerrFin) | Tabs, cards, request windows |
| [Doomsday](https://github.com/tjklint/jellyfin-doomsday) | Header button, colours of the page |
| [AI Upscaler](https://github.com/Kuschel-code/JellyfinUpscalerPlugin) | Menu in the player |
| [Collection Sections](https://github.com/IAmParadox27/jellyfin-plugin-collection-sections) | Rows on the home page |
| [HoverTrailer](https://github.com/Fovty/HoverTrailer) | Trailer preview |
| [MDBList Ratings](https://github.com/Druidblack/Jellyfin.Plugin.MDBList_Ratings) | Ratings on the details page |
| [Achievement Badges](https://github.com/ZL154/AchievementBadges_for_Jellyfin) | Achievements page, friends, settings |

Plugins without a page of their own, such as metadata providers, need no styling and simply work.

## Troubleshooting

1. **Nothing changed, or an old version shows up.** Reload with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>. In apps, sign out and in again. The CDN can take up to 12 hours to pick up a new version from `@main`.
2. **The details page shows a poster instead of a large picture.** Turn on Settings > Display > Backdrops. Every user sets this for themselves. Items without a backdrop show their poster at the top right.
3. **It stutters.** Turn off refraction (see above), or lower `--gls-blur`.
4. **Something overlaps or looks broken.** Remove other custom CSS first. If it is still there, [open an issue](https://github.com/Paspke/glassly/issues/new/choose) with a screenshot, your Jellyfin version and your browser.

## Contributing

The theme lives in [`theme/src`](theme/src), one file per area. `theme/glassly.css`, `theme/glassly-no-covers.css` and `theme/extras` are built from it, so please do not edit them directly.

```bash
pip install -r tools/requirements.txt
python tools/build_theme.py
python tools/check.py
```

The check looks for CSS errors and dead links. GitHub runs it on every push and pull request, and also makes sure that the built files are up to date.

[`theme.yaml`](theme.yaml) describes the theme and its options for the browser preview.

Logo, icons and the login background are drawn by `tools/build_logo.py`, `tools/build_favicon.py` and `tools/build_branding.py`. These also need `playwright install chromium`.

Found a bug or have an idea? [Open an issue](https://github.com/Paspke/glassly/issues/new/choose).

## Credits

- Font: [Figtree](https://github.com/erikdkennedy/figtree) by Erik Kennedy, [SIL OFL 1.1](assets/fonts/OFL.txt)
- Icons: [Material Icons Round](https://github.com/google/material-design-icons) by Google, [Apache 2.0](theme/fonts/LICENSE-MaterialIcons.txt)
- Screenshots show *Sintel*, *Big Buck Bunny*, *Tears of Steel*, *Elephants Dream* and *Cosmos Laundromat*, © Blender Foundation, [CC BY](https://creativecommons.org/licenses/by/4.0/), and film posters in the public domain.

Glassly is an independent project and is not affiliated with Jellyfin. Released under the [MIT License](LICENSE).
