# Deivi Boja, portfolio

A pixel-art village at night. Every building opens a section of the portfolio. React and Vite, no other runtime libraries.

    npm install
    npm run dev       # http://localhost:5173
    npm run build     # production build in dist/

## Change the text

Everything written on the site is in `src/data/content.js`: projects, skills, experience, education, contact links.

- **New project:** copy a block in `projects`. Put the screenshot in `public/shots` (1200 x 675).
- **Website or code link:** fill in `live` or `code`. The button appears on its own.
- **New CV:** replace `public/Deivi_Boja_CV.pdf`.

## Change the art

The pictures are drawn by Python scripts in `art/` (needs `numpy` and `Pillow`). `npm run art` rebuilds `public/art` and `src/village.json`, which holds the positions of doors, lamps and chimneys.

| File | Draws |
|---|---|
| `art/px.py` | Materials, windows, lamps, sign letters and the night lighting |
| `art/buildings.py` | The six buildings and the props |
| `art/scene.py` | Sky, moon, hills, paving, water |
| `art/build.py` | Places everything: `landscape()` for desktop, `portrait()` for phones |
| `art/gothic.py` | Ruined castle, dead trees, misty forest, the branches in the corners |
| `art/extras.py` | The skeleton and his raven, project covers, portrait, favicon |

The room behind every pop-up is not a picture: it is one SVG in `src/components/RoomScene.jsx`, copied from `design/dark-room-reference.html`. Projects on a computer uses `src/components/CornerScene.jsx` instead, where the decoration stands along the sides of a wider panel. The panel around the text is styled in `src/components/Room.css`.

To keep rooms smooth on phones, everything that moves in them is a small separate element (`Moving` in `RoomScene.jsx`) and only animates `transform` and `opacity`. Don't animate parts inside the big scene SVG: that can make the browser redraw the whole room.
