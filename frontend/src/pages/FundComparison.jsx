import { useState, useEffect } from 'react'
import { fetchFunds, compareFunds, fetchFundHistory } from '../api/axios'
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, Legend } from 'recharts'

const COLORS = ['#818cf8', '#34d399', '#f59e0b']

export default function FundComparison() {
  const [funds, setFunds] = useState([])
  const [selected, setSelected] = useState(['', '', ''])
  const [result, setResult] = useState(null)
  const [chartData, setChartData] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => { fetchFunds().then(r => setFunds(r.data)) }, [])

  const handleSelect = (i, v) => {
    const n = [...selected]; n[i] = v; setSelected(n)
  }

  const compare = async () => {
    const valid = selected.filter(Boolean)
    if (valid.length < 2) return alert('Select at least 2 funds')
    setLoading(true)
    try {
      const res = await compareFunds(valid)
      setResult(res.data)
      const hists = await Promise.all(valid.map(f => fetchFundHistory(f)))
      const merged = {}
      hists.forEach(h => {
        h.data.dates.forEach((d, i) => {
          if (!merged[d]) merged[d] = { date: d }
          merged[d][h.data.fund_name] = h.data.prices[i]
        })
      })
      setChartData(Object.values(merged).sort((a, b) => a.date.localeCompare(b.date)))
    } catch (e) { console.error(e) }
    setLoading(false)
  }

  const barData = result?.funds.map(f => ({
    name: f.fund_name,
    CAGR: +(f.cagr * 100).toFixed(2),
    Volatility: +(f.volatility * 100).toFixed(2),
    'Max Drawdown': +(f.max_drawdown * 100).toFixed(2),
    'Sharpe Ratio': +f.sharpe_ratio.toFixed(2),
  }))

  return (
    <div className="space-y-6 animate-[fadeIn_0.5s_ease-out]">
      <div>
        <h1 className="text-3xl font-bold text-white">Fund Comparison</h1>
        <p className="text-slate-400 mt-1">Compare up to 3 mutual funds side-by-side</p>
      </div>

      <div className="flex gap-3 flex-wrap">
        {[0, 1, 2].map(i => (
          <select key={i} value={selected[i]} onChange={e => handleSelect(i, e.target.value)}
            className="bg-[#1e293b] border border-slate-600 rounded-lg px-4 py-2.5 text-white flex-1 min-w-[160px] focus:border-indigo-500 focus:outline-none">
            <option value="">Fund {i + 1}{i < 2 ? ' *' : ' (optional)'}</option>
            {funds.map(f => <option key={f} value={f}>{f}</option>)}
          </select>
        ))}
        <button onClick={compare} disabled={loading}
          className="bg-indigo-500 hover:bg-indigo-600 text-white px-6 py-2.5 rounded-lg font-semibold transition-colors disabled:opacity-50">
          {loading ? 'Comparing...' : 'Compare'}
        </button>
      </div>

      {result && (
        <div className="space-y-6">
          <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
            <h2 className="text-lg font-semibold text-white mb-4">Performance Overlay</h2>
            <ResponsiveContainer width="100%" height={350}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="date" stroke="#94a3b8" tick={{ fontSize: 11 }} tickFormatter={d => d.slice(0, 7)} />
                <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: 8 }} />
                <Legend />
                {result.funds.map((f, i) => (
                  <Line key={f.fund_name} type="monotone" dataKey={f.fund_name} stroke={COLORS[i]} strokeWidth={2} dot={false} />
                ))}
              </LineChart>
            </ResponsiveContainer>
          </div>

          <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
            <h2 className="text-lg font-semibold text-white mb-4">Metrics Comparison</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={barData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="name" stroke="#94a3b8" />
                <YAxis stroke="#94a3b8" />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: 8 }} />
                <Legend />
                <Bar dataKey="CAGR" fill="#34d399" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Volatility" fill="#f59e0b" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Sharpe Ratio" fill="#818cf8" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-slate-700">
                  <th className="text-left p-3 text-slate-400">Metric</th>
                  {result.funds.map(f => <th key={f.fund_name} className="text-left p-3 text-white">{f.fund_name}</th>)}
                </tr>
              </thead>
              <tbody>
                {['cagr', 'volatility', 'sharpe_ratio', 'max_drawdown', 'risk_score', 'risk_category'].map(m => (
                  <tr key={m} className="border-b border-slate-800">
                    <td className="p-3 text-slate-400 capitalize">{m.replace('_', ' ')}</td>
                    {result.funds.map(f => (
                      <td key={f.fund_name} className="p-3 text-white">
                        {typeof f[m] === 'number' ? (m.includes('ratio') || m.includes('score') ? f[m].toFixed(4) : (f[m] * 100).toFixed(2) + '%') : f[m]?.toUpperCase()}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  )
}
