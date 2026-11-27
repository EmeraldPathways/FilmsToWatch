# Films to Watch

A watchlist of films, sorted into tabs by country (Korean, Chinese, Japanese) and genre (horror, drama, thriller, crime, comedy, romance, historical, documentary, animation).

The site is built and published to GitHub Pages automatically on every push to `main`.

## Adding a film

Add an entry to `data/films.json`:

```json
{
  "id": "film-title-in-kebab-case",
  "t": "Film Title",
  "k": "",                      
  "y": 2024,
  "d": "Director Name",
  "o": "Country",
  "rt": "",
  "g": ["Drama", "Thriller"],
  "s": "One or two sentences on the plot.",
  "a": "",
  "w": "",
  "c": "korean",
  "tags": ["drama", "thriller"],
  "pick": false,
  "kind": "rec",
  "why": "Recommended"
}
```

- `k`: original-language title (optional)
- `rt`: runtime, `a`: awards line, `w`: content note (all optional)
- `c`: country tab: `korean`, `chinese`, `japanese` or `other`
- `tags`: genre tabs: `horror`, `drama`, `thriller`, `crime`, `comedy`, `romance`, `historical`, `documentary`, `animation`
- `kind`: `thread` (your picks), `director` (more from a director) or `rec` (recommended)

To add a poster, put a JPEG at `posters/<id>.jpg`. Films without one get a title card.

## Building locally

```sh
python src/build.py
# open site/index.html
```
