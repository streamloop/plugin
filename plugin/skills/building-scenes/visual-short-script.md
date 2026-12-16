# One clock for the visual short

Append this helper to the module in visual-short-skeleton. Times are milliseconds. The first instant of a new chapter belongs to that chapter. At the end the last chapter remains visible. A new observation resets automatic playback. Passing elapsedMs overrides the clock for operator control or deterministic previews.

~~~tsx
function locate(beats:Beat[], t:number) {
  let local = Math.max(0,t)
  for (let i=0;i<beats.length;i++) {
    const duration = beats[i].durationMs
    if (local < duration || i===beats.length-1) return {index:i,local:Math.min(duration,local)}
    local -= duration
  }
  return {index:0,local:0}
}
function usePlayhead(length:number, external:number|undefined, observation:string) {
  const [stamp,setStamp]=useState({observation,t:0})
  useEffect(()=>{
    if(external!==undefined || length<=0) return
    const start=performance.now()
    let handle=0
    const tick=(now:number)=>{
      const t=Math.max(0,Math.min(length,now-start))
      setStamp({observation,t})
      if(t<length) handle=requestAnimationFrame(tick)
    }
    tick(start)
    return ()=>cancelAnimationFrame(handle)
  },[length,external,observation])
  if(external!==undefined) return Number.isNaN(external)?0:Math.min(length,Math.max(0,external))
  return stamp.observation===observation?stamp.t:0
}
~~~

For hold, freeze elapsedMs at its current value. For seek, set it to the desired timestamp. To replay from the beginning send zero and then advance the external clock or release the override. Do not mix automatic and operator progression. For an explicitly looping show use the total duration as a modulus on a single authoritative clock and swap pending observations at the boundary. Refresh of a stale input should change the source state even when paused. For a recorded voice use the actual cue times. Check zero, every boundary minus one millisecond, the boundary itself, the full duration and a late seek. Test the final still with reduced motion.
