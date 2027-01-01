import './RoomScene.css'

/** Stone patterns and the small things that appear more than once. */
export function SceneDefs() {
  return (
    <defs>
      <pattern id="room-wall" width="64" height="20" patternUnits="userSpaceOnUse">
        <rect width="64" height="20" fill="#121316" />
        <rect x="0" y="0" width="15" height="9" fill="#2b2e36" />
        <rect x="16" y="0" width="23" height="9" fill="#31353e" />
        <rect x="40" y="0" width="23" height="9" fill="#272a32" />
        <rect x="0" y="10" width="7" height="9" fill="#262930" />
        <rect x="8" y="10" width="23" height="9" fill="#2b2e36" />
        <rect x="32" y="10" width="23" height="9" fill="#30343c" />
        <rect x="56" y="10" width="8" height="9" fill="#2a2d35" />
        <rect x="0" y="0" width="15" height="1" fill="#3a3e48" />
        <rect x="16" y="0" width="23" height="1" fill="#3a3e48" />
        <rect x="40" y="0" width="23" height="1" fill="#3a3e48" />
        <rect x="0" y="10" width="7" height="1" fill="#3a3e48" />
        <rect x="8" y="10" width="23" height="1" fill="#3a3e48" />
        <rect x="32" y="10" width="23" height="1" fill="#3a3e48" />
        <rect x="56" y="10" width="8" height="1" fill="#3a3e48" />
        <rect x="0" y="8" width="15" height="1" fill="#1f2229" />
        <rect x="16" y="8" width="23" height="1" fill="#1f2229" />
        <rect x="40" y="8" width="23" height="1" fill="#1f2229" />
        <rect x="0" y="18" width="7" height="1" fill="#1f2229" />
        <rect x="8" y="18" width="23" height="1" fill="#1f2229" />
        <rect x="32" y="18" width="23" height="1" fill="#1f2229" />
        <rect x="56" y="18" width="8" height="1" fill="#1f2229" />
      </pattern>
      <pattern id="room-floor" width="48" height="16" patternUnits="userSpaceOnUse">
        <rect width="48" height="16" fill="#0b0c0f" />
        <rect x="0" y="0" width="23" height="7" fill="#1e2129" />
        <rect x="24" y="0" width="23" height="7" fill="#22252e" />
        <rect x="0" y="8" width="11" height="7" fill="#1a1d24" />
        <rect x="12" y="8" width="23" height="7" fill="#1f222a" />
        <rect x="36" y="8" width="11" height="7" fill="#1b1e25" />
        <rect x="0" y="0" width="23" height="1" fill="#2c3039" />
        <rect x="24" y="0" width="23" height="1" fill="#2c3039" />
        <rect x="0" y="8" width="11" height="1" fill="#2c3039" />
        <rect x="12" y="8" width="23" height="1" fill="#2c3039" />
        <rect x="36" y="8" width="11" height="1" fill="#2c3039" />
      </pattern>
      <pattern id="room-chain" width="3" height="4" patternUnits="userSpaceOnUse">
        <rect x="0" y="0" width="3" height="1" fill="#6b717d" />
        <rect x="0" y="1" width="1" height="2" fill="#4b515c" />
        <rect x="2" y="1" width="1" height="2" fill="#4b515c" />
        <rect x="0" y="3" width="3" height="1" fill="#3a3e48" />
      </pattern>
      <g id="room-bottle">
        <rect x="1" y="0" width="3" height="2" fill="#b08d4f" />
        <rect x="2" y="2" width="1" height="2" fill="#1d2e24" />
        <rect x="1" y="4" width="3" height="1" fill="#1d2e24" />
        <rect x="0" y="5" width="5" height="9" fill="#1d2e24" />
        <rect x="1" y="5" width="1" height="2" fill="#3f6150" />
        <rect x="1" y="7" width="3" height="4" fill="#e4dfd2" />
        <rect x="2" y="9" width="1" height="1" fill="#b9b3a6" />
      </g>
      <g id="room-potion">
        <rect x="2" y="0" width="1" height="1" fill="#b08d4f" />
        <rect x="2" y="1" width="1" height="1" fill="#6b717d" />
        <rect x="1" y="2" width="3" height="1" fill="#6b717d" />
        <rect x="0" y="3" width="5" height="4" fill="#6b717d" />
        <rect x="1" y="4" width="3" height="2" fill="#e0773a" />
        <rect x="1" y="3" width="1" height="1" fill="#a3a9b4" />
      </g>
      <g id="room-spider" fill="#0b0c0f">
        <rect x="0" y="0" width="1" height="1" />
        <rect x="2" y="0" width="1" height="1" />
        <rect x="8" y="0" width="1" height="1" />
        <rect x="10" y="0" width="1" height="1" />
        <rect x="1" y="1" width="1" height="1" />
        <rect x="3" y="1" width="1" height="1" />
        <rect x="7" y="1" width="1" height="1" />
        <rect x="9" y="1" width="1" height="1" />
        <rect x="2" y="2" width="1" height="1" />
        <rect x="4" y="2" width="3" height="1" />
        <rect x="8" y="2" width="1" height="1" />
        <rect x="3" y="3" width="5" height="1" />
        <rect x="3" y="4" width="2" height="1" />
        <rect x="5" y="4" width="1" height="1" fill="#e0773a" />
        <rect x="6" y="4" width="2" height="1" />
        <rect x="2" y="5" width="1" height="1" />
        <rect x="4" y="5" width="3" height="1" />
        <rect x="8" y="5" width="1" height="1" />
        <rect x="1" y="6" width="1" height="1" />
        <rect x="3" y="6" width="1" height="1" />
        <rect x="7" y="6" width="1" height="1" />
        <rect x="9" y="6" width="1" height="1" />
        <rect x="0" y="7" width="1" height="1" />
        <rect x="2" y="7" width="1" height="1" />
        <rect x="8" y="7" width="1" height="1" />
        <rect x="10" y="7" width="1" height="1" />
      </g>
      <g id="room-web" fill="none" stroke="#e4dfd2" strokeOpacity=".3" strokeWidth="1">
        <path d="M0 0H26M0 0L24 10M0 0L18 18M0 0L10 24M0 0V26" />
        <path d="M8 0L7 4L4 7L0 8" />
        <path d="M16 0L15 6L11 12L6 15L0 16" />
        <path d="M24 0L22 9L17 17L9 22L0 24" />
      </g>
    </defs>
  )
}

/**
 * The gothic chapel behind every pop-up room. Copied from design/dark-room-reference.html.
 * One unit is one art pixel. `rows` is 180 for the 16:9 room; taller windows get more wall,
 * in steps of 16 so the flagstones keep their pattern.
 */
export default function RoomScene({ rows = 180, style }) {
  const drop = rows - 180
  return (
    <svg className="scene" viewBox={`0 0 320 ${rows}`} style={style} shapeRendering="crispEdges" aria-hidden="true" focusable="false">
      <SceneDefs />
      {/* ceiling, wall, baseboard, floor */}
      <rect x="0" y="0" width="320" height="6" fill="#121316" />
      <rect x="0" y="6" width="320" height="1" fill="#2b2e36" />
      <rect x="0" y="7" width="320" height={137 + drop} fill="url(#room-wall)" />
      <g transform={`translate(0 ${drop})`}>
        <rect x="0" y="144" width="320" height="1" fill="#3a3e48" />
        <rect x="0" y="145" width="320" height="1" fill="#0b0c0f" />
        <rect x="0" y="146" width="320" height="34" fill="url(#room-floor)" />
      </g>
      {/* window, moon, the light that falls from it */}
      <polygon points="20,72 20,34 36,18 52,34 52,72" fill="#3a3e48" />
      <polygon points="24,72 24,32 36,20 48,32 48,72" fill="#232833" />
      <rect x="27" y="31" width="1" height="1" fill="#e4dfd2" fillOpacity=".45" />
      <rect x="31" y="40" width="1" height="1" fill="#e4dfd2" fillOpacity=".45" />
      <rect x="26" y="58" width="1" height="1" fill="#e4dfd2" fillOpacity=".45" />
      <g fill="#e4dfd2" fillOpacity=".9">
        <rect x="40" y="29" width="3" height="1" />
        <rect x="39" y="30" width="5" height="1" />
        <rect x="38" y="31" width="7" height="1" />
        <rect x="38" y="32" width="7" height="1" />
        <rect x="38" y="33" width="7" height="1" />
        <rect x="39" y="34" width="5" height="1" />
        <rect x="40" y="35" width="3" height="1" />
      </g>
      <rect x="41" y="32" width="1" height="1" fill="#c9c2b0" />
      <rect x="35" y="20" width="2" height="52" fill="#3a3e48" />
      <rect x="24" y="48" width="24" height="2" fill="#3a3e48" />
      <rect x="18" y="72" width="36" height="3" fill="#4b515c" />
      <rect x="18" y="75" width="36" height="1" fill="#0b0c0f" />
      <polygon points={`24,75 48,75 70,${144 + drop} 10,${144 + drop}`} fill="#e4dfd2" fillOpacity=".06" />
      <rect className="mote" x="30" y="110" width="1" height="1" fill="#e4dfd2" />
      <rect className="mote m2" x="40" y="122" width="1" height="1" fill="#e4dfd2" />
      <rect className="mote m3" x="24" y="132" width="1" height="1" fill="#e4dfd2" />
      {/* wall candles */}
      <g>
        <rect x="1" y="43" width="11" height="19" fill="#e0773a" fillOpacity=".05" />
        <rect x="3" y="46" width="7" height="13" fill="#e0773a" fillOpacity=".1" />
        <g className="flame">
          <rect x="6" y="49" width="1" height="1" fill="#e0773a" />
          <rect x="5" y="50" width="3" height="1" fill="#e0773a" />
          <rect x="6" y="50" width="1" height="1" fill="#d9bd7e" />
          <rect x="5" y="51" width="3" height="1" fill="#e0773a" />
          <rect x="6" y="51" width="1" height="1" fill="#d9bd7e" />
          <rect x="6" y="52" width="1" height="1" fill="#e0773a" />
        </g>
        <rect x="5" y="53" width="3" height="6" fill="#d6cfbf" />
        <rect x="4" y="59" width="5" height="1" fill="#4b515c" />
        <rect x="4" y="60" width="1" height="3" fill="#4b515c" />
      </g>
      <g transform="translate(307 0)">
        <rect x="1" y="43" width="11" height="19" fill="#e0773a" fillOpacity=".05" />
        <rect x="3" y="46" width="7" height="13" fill="#e0773a" fillOpacity=".1" />
        <g className="flame">
          <rect x="6" y="49" width="1" height="1" fill="#e0773a" />
          <rect x="5" y="50" width="3" height="1" fill="#e0773a" />
          <rect x="6" y="50" width="1" height="1" fill="#d9bd7e" />
          <rect x="5" y="51" width="3" height="1" fill="#e0773a" />
          <rect x="6" y="51" width="1" height="1" fill="#d9bd7e" />
          <rect x="6" y="52" width="1" height="1" fill="#e0773a" />
        </g>
        <rect x="5" y="53" width="3" height="6" fill="#d6cfbf" />
        <rect x="4" y="59" width="5" height="1" fill="#4b515c" />
        <rect x="4" y="60" width="1" height="3" fill="#4b515c" />
      </g>
      {/* shelf: bottles, potions, cat */}
      <rect x="6" y="96" width="70" height="1" fill="#5b616c" />
      <rect x="6" y="97" width="70" height="2" fill="#4b515c" />
      <rect x="6" y="99" width="70" height="1" fill="#0b0c0f" />
      <rect x="10" y="100" width="2" height="4" fill="#3a3e48" />
      <rect x="68" y="100" width="2" height="4" fill="#3a3e48" />
      <use href="#room-bottle" x="9" y="82" />
      <use href="#room-bottle" x="16" y="82" />
      <use href="#room-bottle" x="23" y="82" />
      <use href="#room-bottle" x="30" y="82" />
      <use href="#room-potion" x="40" y="89" />
      <use href="#room-potion" x="47" y="89" />
      <g transform="translate(64 86)" fill="#0b0c0f">
        <rect x="0" y="0" width="1" height="2" />
        <rect x="1" y="1" width="1" height="1" />
        <rect x="6" y="0" width="1" height="2" />
        <rect x="5" y="1" width="1" height="1" />
        <rect x="0" y="2" width="7" height="8" />
        <rect x="7" y="8" width="2" height="1" />
        <rect x="8" y="6" width="1" height="2" />
      </g>
      <g fill="#d9bd7e">
        <rect className="eye" x="65" y="89" width="1" height="1" />
        <rect className="eye" x="69" y="89" width="1" height="1" />
      </g>
      {/* cobwebs */}
      <use href="#room-web" />
      <use href="#room-web" transform="translate(320 0) scale(-1 1)" />
      {/* spiders */}
      <g className="sway" style={{ transformOrigin: '15px 0px' }}>
        <rect x="15" y="0" width="1" height="34" fill="#e4dfd2" fillOpacity=".35" />
        <use href="#room-spider" x="10" y="34" />
      </g>
      <g className="sway" style={{ transformOrigin: '67px 0px' }}>
        <rect x="67" y="0" width="1" height="64" fill="#e4dfd2" fillOpacity=".35" />
        <use href="#room-spider" x="62" y="64" />
      </g>
      <g className="sway" style={{ transformOrigin: '311px 0px' }}>
        <rect x="311" y="0" width="1" height="28" fill="#e4dfd2" fillOpacity=".35" />
        <use href="#room-spider" x="306" y="28" />
      </g>
      {/* chain */}
      <rect x="290" y="6" width="7" height="2" fill="#4b515c" />
      <rect x="292" y="8" width="3" height="48" fill="url(#room-chain)" />
      <rect x="290" y="56" width="7" height="2" fill="#4b515c" />
      {/* skeleton */}
      <g transform={`translate(297 ${127 + drop})`}>
        <g fill="#d5cfc0">
          <rect x="3" y="0" width="3" height="1" />
          <rect x="2" y="1" width="5" height="1" />
          <rect x="1" y="2" width="1" height="1" />
          <rect x="3" y="2" width="3" height="1" />
          <rect x="7" y="2" width="1" height="1" />
          <rect x="2" y="3" width="2" height="1" />
          <rect x="5" y="3" width="2" height="1" />
          <rect x="3" y="4" width="3" height="1" />
          <rect x="4" y="5" width="1" height="1" />
          <rect x="2" y="6" width="5" height="1" />
          <rect x="1" y="7" width="7" height="1" />
          <rect x="1" y="8" width="1" height="1" />
          <rect x="3" y="8" width="1" height="1" />
          <rect x="5" y="8" width="1" height="1" />
          <rect x="7" y="8" width="1" height="1" />
          <rect x="1" y="9" width="7" height="1" />
          <rect x="1" y="10" width="1" height="1" />
          <rect x="3" y="10" width="1" height="1" />
          <rect x="5" y="10" width="1" height="1" />
          <rect x="7" y="10" width="1" height="1" />
          <rect x="1" y="11" width="7" height="1" />
          <rect x="2" y="12" width="5" height="1" />
          <rect x="4" y="13" width="1" height="1" />
          <rect x="3" y="14" width="3" height="1" />
          <rect x="2" y="15" width="1" height="3" />
          <rect x="6" y="15" width="1" height="3" />
          <rect x="1" y="18" width="2" height="1" />
          <rect x="6" y="18" width="2" height="1" />
        </g>
        <g fill="#0b0c0f">
          <rect x="2" y="2" width="1" height="1" />
          <rect x="6" y="2" width="1" height="1" />
          <rect x="4" y="3" width="1" height="1" />
        </g>
      </g>
      {/* vignette */}
      <rect x="0" y="0" width="320" height={rows} fill="none" stroke="#0b0c0f" strokeWidth="8" strokeOpacity=".45" />
      <rect x="0" y="0" width="320" height={rows} fill="none" stroke="#0b0c0f" strokeWidth="16" strokeOpacity=".2" />
    </svg>
  )
}
