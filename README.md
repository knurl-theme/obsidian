# Knurl for Obsidian

Mid-century modernism for the working desk. A theme for [Obsidian](https://obsidian.md), in light and dark.

<a href="https://knurl-theme.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/cobalt-dark.webp">
    <img src="docs/screenshots/cobalt-light.webp" alt="Obsidian in Knurl Cobalt">
  </picture>
</a>

## Install

In Obsidian, go to **Settings → Appearance**, choose **Manage** next to **Themes**, and search for Knurl. It's also in the [community directory](https://community.obsidian.md/themes/knurl).

To install it by hand, download `manifest.json` and `theme.css` from the [latest release](https://github.com/knurl-theme/obsidian/releases/latest) and put both in `.obsidian/themes/Knurl` inside your vault.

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
