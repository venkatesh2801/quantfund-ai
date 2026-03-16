export default function FundCard({ fund, onClick }) {
  const riskColors = {
    low: 'bg-emerald-500/20 text-emerald-400 border-emerald-500/30',
    moderate: 'bg-amber-500/20 text-amber-400 border-amber-500/30',
    high: 'bg-red-500/20 text-red-400 border-red-500/30',
  }
  const badgeCls = riskColors[fund.risk_category] || riskColors.moderate

  return (
    <div
      onClick={onClick}
      className="bg-[#1e293b] border border-slate-700 rounded-xl p-5 cursor-pointer transition-all duration-200 hover:border-indigo-500/50 hover:shadow-lg hover:shadow-indigo-500/5 hover:scale-[1.01]"
    >
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-lg font-bold text-white">{fund.fund_name}</h3>
        <span className={`text-xs font-semibold px-3 py-1 rounded-full border ${badgeCls}`}>
          {fund.risk_category?.toUpperCase()}
        </span>
      </div>
      <div className="grid grid-cols-2 gap-3 text-sm">
        <div>
          <span className="text-slate-400">CAGR</span>
          <p className="text-emerald-400 font-semibold">{(fund.cagr * 100).toFixed(2)}%</p>
        </div>
        <div>
          <span className="text-slate-400">Volatility</span>
          <p className="text-amber-400 font-semibold">{(fund.volatility * 100).toFixed(2)}%</p>
        </div>
        <div>
          <span className="text-slate-400">Sharpe</span>
          <p className="text-cyan-400 font-semibold">{fund.sharpe_ratio?.toFixed(2)}</p>
        </div>
        <div>
          <span className="text-slate-400">Max DD</span>
          <p className="text-red-400 font-semibold">{(fund.max_drawdown * 100).toFixed(2)}%</p>
        </div>
      </div>
    </div>
  )
}
