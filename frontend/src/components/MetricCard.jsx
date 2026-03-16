export default function MetricCard({ label, value, icon, color = 'indigo', subtitle }) {
  const colorMap = {
    indigo: 'from-indigo-500/20 to-indigo-600/10 border-indigo-500/30 text-indigo-300',
    green: 'from-emerald-500/20 to-emerald-600/10 border-emerald-500/30 text-emerald-300',
    red: 'from-red-500/20 to-red-600/10 border-red-500/30 text-red-300',
    amber: 'from-amber-500/20 to-amber-600/10 border-amber-500/30 text-amber-300',
    purple: 'from-purple-500/20 to-purple-600/10 border-purple-500/30 text-purple-300',
    cyan: 'from-cyan-500/20 to-cyan-600/10 border-cyan-500/30 text-cyan-300',
  }
  const cls = colorMap[color] || colorMap.indigo

  return (
    <div className={`bg-gradient-to-br ${cls} border rounded-xl p-5 transition-transform duration-200 hover:scale-[1.02]`}>
      <div className="flex items-center justify-between mb-2">
        <span className="text-sm font-medium text-slate-400">{label}</span>
        <span className="text-xl">{icon}</span>
      </div>
      <p className="text-2xl font-bold text-white">{value}</p>
      {subtitle && <p className="text-xs text-slate-400 mt-1">{subtitle}</p>}
    </div>
  )
}
