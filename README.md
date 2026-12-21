# Knurl for Obsidian

Mid-century modernism for the working desk. A theme for [Obsidian](https://obsidian.md), in light and dark.

<a href="https://knurl-theme.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/poster-dark.webp">
    <img src="docs/screenshots/poster-light.webp" alt="Obsidian in Knurl Poster">
  </picture>
</a>

## Install

In Obsidian, go to **Settings → Appearance**, choose **Manage** next to **Themes**, and search for Knurl. It's also in the [community directory](https://community.obsidian.md/themes/knurl).

To install it by hand, download `manifest.json` and `theme.css` from the [latest release](https://github.com/knurl-theme/obsidian/releases/latest) and put both in `.obsidian/themes/Knurl` inside your vault.

## Themes

Knurl starts in Poster. For Brass, Enamel or Patina, install the [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin and choose one under **Knurl**.

## Details

- **Color.** Gray for surfaces and text. The theme's main color is for links, tags, selection and focus.
- **Type.** IBM Plex Sans for text and Geist Mono for code, built into the theme. Fonts you choose in Appearance take their place.
- **Updates.** Knurl works almost entirely through Obsidian's own [CSS variables](https://docs.obsidian.md/Reference/CSS+variables/CSS+variables), so it should hold up as the app changes.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette, raises the version and publishes the release.

## License

[MIT](LICENSE). IBM Plex is by IBM and Geist Mono is by Vercel, both under the SIL Open Font License ([Plex](fonts/OFL-Plex.txt), [Geist](fonts/OFL-Geist.txt)).
