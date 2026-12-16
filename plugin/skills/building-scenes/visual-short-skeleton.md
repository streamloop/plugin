# Visual short stage

Use this as a complete Streamloop web source for a chronological comparison with a common nonnegative scale. Place the timing helper from visual-short-script in the same TSX module. Use a single 1920 × 1080 Video layer. The input is an ordered array of chapters, one source credit and a timestamp. Bind a source's rows as chapters when the shape matches. Transform other feeds once. Use a web source per independently timed layer. Keep a single owner of elapsed time. The operator can supply elapsedMs through a numeric control to scrub or hold the last still. Without that prop this example plays once from component mount. For exact frame-entry sync supply the show's own elapsed time.

~~~tsx
import {useEffect, useState} from 'react'
type Beat = {id:string, title:string, caption:string, value:number, unit:string, durationMs:number}
type Props = {chapters:Beat[], credit:string, asOf:string, elapsedMs?:number, reduced?:boolean}
export default function App({chapters,credit,asOf,elapsedMs,reduced}:Props) {
  const valid = Array.isArray(chapters) && chapters.length > 0 && chapters.every(b =>
    b && b.id && b.title && b.caption && Number.isFinite(b.value) && b.value >= 0 &&
    b.unit === chapters[0].unit && Number.isFinite(b.durationMs) && b.durationMs > 0)
  const beats = valid ? chapters : []
  const length = beats.reduce((n,b) => n + b.durationMs, 0)
  const t = usePlayhead(length, elapsedMs, asOf)
  if (!valid) return <div style={{background:'#0b1219',color:'#f0efec',height:'100%',padding:'8%',fontSize:42}}>Data unavailable</div>
  const {index, local} = locate(beats,t)
  const b = beats[index]
  const max = Math.max(...beats.map(v => v.value)) || 1
  const complete = reduced || t >= length
  const progress = complete ? 1 : 1 - Math.pow(1-Math.min(1,local/Math.min(500,b.durationMs/3)),3)
  const label = new Intl.NumberFormat('en-US',{maximumFractionDigits:2}).format(b.value)+' '+b.unit
  return <svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="0 0 1920 1080" role="img" aria-label={b.title+' '+label+' '+b.caption} fill="#f0efec" fontFamily="Figtree, sans-serif">
    <rect width="1920" height="1080" fill="#0b1219"/>
    <text x="100" y="100" fontSize="25" letterSpacing="3">{index+1} / {beats.length}</text>
    <text x="100" y="235" fontFamily="Newsreader, serif" fontSize="76">{b.title}</text>
    <text x="100" y="570" fontFamily="Newsreader, serif" fontSize="190">{label}</text>
    <rect x="100" y="665" width="1720" height="18" rx="9" fill="#273847"/>
    <rect x="100" y="665" width={1720*b.value/max*progress} height="18" rx="9" fill="#81cffe"/>
    <text x="100" y="845" fontSize="40">{b.caption}</text>
    <text x="100" y="992" fontSize="25" fill="#aebac5">{credit} · {asOf}</text>
  </svg>
}
~~~

Use concise labels. The sample reserves one caption line. Measure real text including the longest translation and split longer copy across two lines or chapters. Explain the common maximum in the credit. Set the maximum to 100 for percentages shown on an absolute percentage scale. Use explicit precision for tiny changes. Use unique IDs, validate the date and keep the observation stable during playback. For a multi-part edit assemble the complete module locally and submit the source once.

Set the web source styles to load the two families before any other CSS. Check the first stable picture after fonts resolve. Native scene text uses fontFamily directly.

    @import url('https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Newsreader:wght@400&display=swap');
