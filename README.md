# Knurl

Mid-century modernism for the working desk. A theme for [Obsidian](https://obsidian.md), in light and dark.

![One note in four windows: Cobalt and Garnet in light, Copper and Malachite in dark](screenshot-large.png)

## Install

1. Download `manifest.json` and `theme.css` from the [latest release](https://github.com/knurl-theme/obsidian/releases/latest).
2. Put both in a folder named `Knurl` inside your vault's `.obsidian/themes` folder.
3. In Obsidian, go to **Settings → Appearance → Themes** and choose **Knurl**.

## Accents

Knurl starts in Cobalt. For Copper, Garnet or Malachite, install the [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin and choose an accent under **Knurl**.

## Details

- **Color.** Gray for surfaces and text. The accent is for links, tags, selection and focus.
- **Type.** IBM Plex Sans and IBM Plex Mono, built into the theme. Fonts you choose in Appearance take their place.
- **Updates.** Knurl works almost entirely through Obsidian's own [CSS variables](https://docs.obsidian.md/Reference/CSS+variables/CSS+variables), so it should hold up as the app changes.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette, raises the version and publishes the release.

## License

[MIT](LICENSE). IBM Plex is by IBM, under the [SIL Open Font License](fonts/OFL.txt).
