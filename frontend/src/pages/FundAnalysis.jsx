import { useState, useEffect } from 'react'
import { fetchFunds, fetchFundAnalysis, fetchFundHistory } from '../api/axios'
import MetricCard from '../components/MetricCard'
import RiskMeter from '../components/RiskMeter'
import { LineChart, Line, AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'

export default function FundAnalysis() {
  const [funds, setFunds] = useState([])
  const [selected, setSelected] = useState('')
  const [analysis, setAnalysis] = useState(null)
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchFunds().then(r => { setFunds(r.data); if (r.data.length) setSelected(r.data[0]) })
  }, [])

  const analyze = async () => {
    if (!selected) return
    setLoading(true)
    try {
      const [a, h] = await Promise.all([fetchFundAnalysis(selected), fetchFundHistory(selected)])
      setAnalysis(a.data)
      const prices = h.data.dates.map((d, i) => ({ date: d, price: h.data.prices[i] }))
      // compute drawdown series
      let peak = prices[0].price
      const dd = prices.map(p => {
        if (p.price > peak) peak = p.price
        return { date: p.date, price: p.price, drawdown: -((peak - p.price) / peak) * 100 }
      })
      setHistory(dd)
    } catch (e) { console.error(e) }
    setLoading(false)
  }

  return (
    <div className="space-y-6 animate-[fadeIn_0.5s_ease-out]">
      <div>
        <h1 className="text-3xl font-bold text-white">Fund Analysis</h1>
        <p className="text-slate-400 mt-1">Select a fund to view detailed risk analysis</p>
      </div>

      <div className="flex gap-3">
        <select value={selected} onChange={e => setSelected(e.target.value)}
          className="bg-[#1e293b] border border-slate-600 rounded-lg px-4 py-2.5 text-white flex-1 max-w-xs focus:border-indigo-500 focus:outline-none">
          {funds.map(f => <option key={f} value={f}>{f}</option>)}
        </select>
        <button onClick={analyze} disabled={loading}
          className="bg-indigo-500 hover:bg-indigo-600 text-white px-6 py-2.5 rounded-lg font-semibold transition-colors disabled:opacity-50">
          {loading ? 'Analyzing...' : 'Analyze'}
        </button>
      </div>

      {analysis && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-6 gap-4">
            <MetricCard label="CAGR" value={`${(analysis.cagr * 100).toFixed(2)}%`} icon="📈" color="green" />
            <MetricCard label="Volatility" value={`${(analysis.volatility * 100).toFixed(2)}%`} icon="⚡" color="amber" />
            <MetricCard label="Sharpe Ratio" value={analysis.sharpe_ratio.toFixed(2)} icon="📐" color="cyan" />
            <MetricCard label="Max Drawdown" value={`${(analysis.max_drawdown * 100).toFixed(2)}%`} icon="📉" color="red" />
            <MetricCard label="Risk Score" value={analysis.risk_score.toFixed(2)} icon="🎯" color="purple" />
            <MetricCard label="Risk Category" value={analysis.risk_category.toUpperCase()} icon="🏷️" color={analysis.risk_category === 'low' ? 'green' : analysis.risk_category === 'high' ? 'red' : 'amber'} />
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div className="lg:col-span-2 bg-[#1e293b] border border-slate-700 rounded-xl p-6">
              <h2 className="text-lg font-semibold text-white mb-4">Price History</h2>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={history}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="date" stroke="#94a3b8" tick={{ fontSize: 11 }} tickFormatter={d => d.slice(0, 7)} />
                  <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: 8 }} />
                  <Line type="monotone" dataKey="price" stroke="#818cf8" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>

            <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6 flex flex-col items-center justify-center">
              <h2 className="text-lg font-semibold text-white mb-6">Risk Level</h2>
              <RiskMeter level={analysis.risk_category} />
            </div>
          </div>

          <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
            <h2 className="text-lg font-semibold text-white mb-4">Drawdown Chart</h2>
            <ResponsiveContainer width="100%" height={200}>
              <AreaChart data={history}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="date" stroke="#94a3b8" tick={{ fontSize: 11 }} tickFormatter={d => d.slice(0, 7)} />
                <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} unit="%" />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: 8 }} />
                <Area type="monotone" dataKey="drawdown" stroke="#ef4444" fill="#ef444430" />
              </AreaChart>
            </ResponsiveContainer>
          </div>

          <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
            <h2 className="text-lg font-semibold text-white mb-2">Risk Explanation</h2>
            <p className="text-slate-300 leading-relaxed">{analysis.explanation}</p>
          </div>
        </div>
      )}
    </div>
  )
}
