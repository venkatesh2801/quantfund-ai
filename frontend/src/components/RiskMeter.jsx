export default function RiskMeter({ level }) {
  const levels = { low: 25, moderate: 55, high: 85 }
  const colors = { low: '#22c55e', moderate: '#f59e0b', high: '#ef4444' }
  const pct = levels[level] || 50
  const clr = colors[level] || '#f59e0b'
  const rotation = (pct / 100) * 180 - 90

  return (
    <div className="flex flex-col items-center">
      <div className="relative w-48 h-24 overflow-hidden">
        <div className="absolute inset-0 w-48 h-48 rounded-full border-[12px] border-slate-700"
          style={{ clipPath: 'inset(0 0 50% 0)' }} />
        <div
          className="absolute inset-0 w-48 h-48 rounded-full border-[12px] border-transparent transition-all duration-1000"
          style={{
            clipPath: 'inset(0 0 50% 0)',
            borderTopColor: clr,
            borderRightColor: pct > 50 ? clr : 'transparent',
            borderLeftColor: pct > 25 ? clr : 'transparent',
          }}
        />
        <div
          className="absolute bottom-0 left-1/2 w-1 h-20 bg-white rounded-full origin-bottom transition-transform duration-1000"
          style={{ transform: `translateX(-50%) rotate(${rotation}deg)` }}
        />
        <div className="absolute bottom-0 left-1/2 w-3 h-3 bg-white rounded-full -translate-x-1/2 translate-y-1/2" />
      </div>
      <span
        className="mt-3 text-lg font-bold uppercase tracking-wider"
        style={{ color: clr }}
      >
        {level} risk
      </span>
    </div>
  )
}
