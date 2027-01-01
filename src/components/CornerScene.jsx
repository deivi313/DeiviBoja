import { SceneDefs } from './RoomScene.jsx'
import './RoomScene.css'

/**
 * The chapel for rooms with a wide panel (Projects on a computer). Kept simple on purpose:
 * one of each thing, along the sides where the panel leaves room. It fills the whole
 * screen, so things on the right are placed from the right edge and things on the floor from the bottom.
 */
const INK = {
  b: '#d5cfc0', s: '#9d9789', k: '#0b0c0f', i: '#4b515c', I: '#6b717d', w: '#d6cfbf', W: '#a7a192',
}

const SKELETON = `
.....bbbbbb.........
....bbbbbbbb........
....bbbbbbbbs.......
....bbkkbbkks.......
....bbkkbbkks.......
....bbbbkkbbs.......
.....bbbbbbs........
.....bkbkbks........
......bbbbs.........
........s...........
....bbbbbbbbs.......
...b...b....ss......
...b.bbbbbbs.s......
...b...b......s.....
...b.bbbbbbs..s.....
...b...b......s.....
...bb.bbbbs...bb....
....b..b...bbbbbs...
....bb.b..bb...bs...
.....bbbbbb.....b...
....bbbbbbbbbb..bs..
...bb......bbbbbbss.
`
const CAT = `
.k.....k......
.kk...kk......
.kkkkkkk......
.kkkkkkk......
.kkkkkkk......
..kkkkk.......
..kkkkkk......
.kkkkkkkk.....
.kkkkkkkkk....
.kkkkkkkkk....
.kkkkkkkkk..kk
.kkkkkkkkk...k
.kkkkkkkkkkkkk
`

/** Text picture to rectangles, one per run of the same colour. */
function rects(art) {
  const out = []
  art.trim().split('\n').forEach((row, y) => {
    for (let x = 0; x < row.length;) {
      let end = x + 1
      while (row[end] === row[x]) end++
      if (row[x] !== '.') out.push({ x, y, width: end - x, height: 1, fill: INK[row[x]] })
      x = end
    }
  })
  return out
}
const ART = { skeleton: rects(SKELETON), cat: rects(CAT) }

const Sprite = ({ of, x, y }) => <g transform={`translate(${x} ${y})`}>{ART[of].map((r) => <rect key={`${r.x} ${r.y}`} {...r} />)}</g>

/** Stepped circle of candle light. */
const Glow = ({ x, y, r }) => [1, 0.66, 0.36].map((k) => {
  const a = Math.round(r * k)
  const c = Math.round(a * 0.45)
  return <path key={k} d={`M${x - c} ${y - a}H${x + c + 1}L${x + a + 1} ${y - c}V${y + c + 1}L${x + c + 1} ${y + a + 1}H${x - c}L${x - a} ${y + c + 1}V${y - c}Z`} fill="#e0773a" fillOpacity=".055" />
})

/** The wall candle: its iron bracket starts at y. */
const Candle = ({ x, y }) => (
  <g>
    <g className="flame">
      <rect x={x + 1} y={y - 13} width="1" height="5" fill="#e0773a" />
      <rect x={x} y={y - 12} width="3" height="3" fill="#e0773a" />
      <rect x={x + 1} y={y - 11} width="1" height="2" fill="#d9bd7e" />
    </g>
    <rect x={x} y={y - 8} width="3" height="8" fill={INK.w} />
    <rect x={x + 2} y={y - 7} width="1" height="7" fill={INK.W} />
    <rect x={x} y={y - 6} width="1" height="2" fill="#efe9db" />
    <rect x={x - 2} y={y} width="7" height="1" fill={INK.I} />
    <rect x={x - 1} y={y + 1} width="5" height="1" fill={INK.i} />
    <rect x={x + 1} y={y + 2} width="1" height="4" fill={INK.i} />
  </g>
)

const Shelf = ({ x, y, width }) => (
  <g>
    <rect x={x} y={y} width={width} height="1" fill="#5b616c" />
    <rect x={x} y={y + 1} width={width} height="2" fill="#4b515c" />
    <rect x={x} y={y + 3} width={width} height="1" fill="#0b0c0f" />
    <rect x={x + 3} y={y + 4} width="2" height="4" fill="#3a3e48" />
    <rect x={x + width - 5} y={y + 4} width="2" height="4" fill="#3a3e48" />
  </g>
)

const Spider = ({ x, to }) => (
  <g className="sway" style={{ transformOrigin: `${x}px 0px` }}>
    <rect x={x} y="0" width="1" height={to} fill="#e4dfd2" fillOpacity=".35" />
    <use href="#room-spider" x={x - 5} y={to} />
  </g>
)

export default function CornerScene({ cols = 320, rows = 180, style }) {
  const floor = rows - 34
  const mid = Math.round((rows - 180) / 2)
  const R = cols
  return (
    <svg className="scene" viewBox={`0 0 ${cols} ${rows}`} style={style} shapeRendering="crispEdges" aria-hidden="true" focusable="false">
      <SceneDefs />
      <rect width={cols} height="6" fill="#121316" />
      <rect y="6" width={cols} height="1" fill="#2b2e36" />
      <rect y="7" width={cols} height={floor - 9} fill="url(#room-wall)" />
      <g transform={`translate(0 ${floor})`}>
        <rect y="-2" width={cols} height="1" fill="#3a3e48" />
        <rect y="-1" width={cols} height="1" fill="#0b0c0f" />
        <rect width={cols} height="34" fill="url(#room-floor)" />
      </g>
      <rect width={cols} height={rows} fill="none" stroke="#0b0c0f" strokeWidth="8" strokeOpacity=".45" />
      <rect width={cols} height={rows} fill="none" stroke="#0b0c0f" strokeWidth="16" strokeOpacity=".2" />

      {/* left: cobweb, candle, skeleton */}
      <use href="#room-web" />
      <Glow x={12} y={73 + mid} r={17} />
      <Candle x={11} y={84 + mid} />
      <Sprite of="skeleton" x={2} y={floor - 12} />

      {/* right: spider, then the cat and a bottle on a shelf */}
      <Spider x={R - 13} to={36} />
      <Shelf x={R - 25} y={108 + mid} width={25} />
      <Sprite of="cat" x={R - 21} y={95 + mid} />
      <g fill="#d9bd7e">
        <rect className="eye" x={R - 19} y={98 + mid} width="1" height="1" />
        <rect className="eye" x={R - 15} y={98 + mid} width="1" height="1" />
      </g>
      <use href="#room-bottle" x={R - 6} y={94 + mid} />
    </svg>
  )
}
