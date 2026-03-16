import { useState, useEffect } from 'react'
import { fetchFunds, simulateGrowth } from '../api/axios'
import MetricCard from '../components/MetricCard'
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'

export default function Simulator() {
  const [funds, setFunds] = useState([])
  const [form, setForm] = useState({ fund: '', amount: 10000, years: 5 })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchFunds().then(r => { setFunds(r.data); if (r.data.length) setForm(f => ({ ...f, fund: r.data[0] })) })
  }, [])

  const simulate = async () => {
    if (!form.fund) return
    setLoading(true)
    try {
      const res = await simulateGrowth(form)
      setResult(res.data)
    } catch (e) { console.error(e) }
    setLoading(false)
  }

  const chartData = result?.monthly_values.map((v, i) => ({
    label: i % 12 === 0 ? `Year ${i / 12}` : '',
    value: v,
    month: i,
  })) || []

  const gain = result ? result.final_value - result.initial_amount : 0
  const gainPct = result ? ((gain / result.initial_amount) * 100).toFixed(1) : 0

  return (
    <div className="space-y-6 animate-[fadeIn_0.5s_ease-out]">
      <div>
        <h1 className="text-3xl font-bold text-white">Portfolio Growth Simulator</h1>
        <p className="text-slate-400 mt-1">Project your investment growth based on historical returns</p>
      </div>

      <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div>
            <label className="block text-sm text-slate-400 mb-2">Select Fund</label>
            <select value={form.fund} onChange={e => setForm(f => ({ ...f, fund: e.target.value }))}
              className="w-full bg-[#0f172a] border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:border-indigo-500 focus:outline-none">
              {funds.map(f => <option key={f} value={f}>{f}</option>)}
            </select>
          </div>
          <div>
            <label className="block text-sm text-slate-400 mb-2">Investment Amount ($)</label>
            <input type="number" value={form.amount} onChange={e => setForm(f => ({ ...f, amount: +e.target.value }))}
              min={100} step={1000}
              className="w-full bg-[#0f172a] border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:border-indigo-500 focus:outline-none" />
          </div>
          <div>
            <label className="block text-sm text-slate-400 mb-2">Duration (years)</label>
            <input type="number" value={form.years} onChange={e => setForm(f => ({ ...f, years: +e.target.value }))}
              min={1} max={30}
              className="w-full bg-[#0f172a] border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:border-indigo-500 focus:outline-none" />
          </div>
          <div className="flex items-end">
            <button onClick={simulate} disabled={loading}
              className="w-full bg-indigo-500 hover:bg-indigo-600 text-white px-6 py-2.5 rounded-lg font-semibold transition-colors disabled:opacity-50">
              {loading ? 'Simulating...' : 'Simulate'}
            </button>
          </div>
        </div>
      </div>

      {result && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <MetricCard label="Initial Investment" value={`$${result.initial_amount.toLocaleString()}`} icon="💰" color="indigo" />
            <MetricCard label="Final Value" value={`$${result.final_value.toLocaleString()}`} icon="🏦" color="green" />
            <MetricCard label="Total Gain" value={`$${gain.toLocaleString()}`} icon="📈" color={gain >= 0 ? 'green' : 'red'} subtitle={`${gainPct}% return`} />
            <MetricCard label="CAGR Used" value={`${(result.cagr * 100).toFixed(2)}%`} icon="📊" color="purple" subtitle="Historical rate" />
          </div>

          <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
            <h2 className="text-lg font-semibold text-white mb-4">Projected Growth</h2>
            <ResponsiveContainer width="100%" height={350}>
              <AreaChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="label" stroke="#94a3b8" tick={{ fontSize: 11 }} />
                <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} tickFormatter={v => `$${(v / 1000).toFixed(0)}k`} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: 8 }}
                  formatter={v => [`$${v.toLocaleString()}`, 'Value']} />
                <Area type="monotone" dataKey="value" stroke="#818cf8" fill="url(#gradient)" strokeWidth={2} />
                <defs>
                  <linearGradient id="gradient" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#818cf8" stopOpacity={0.3} />
                    <stop offset="95%" stopColor="#818cf8" stopOpacity={0} />
                  </linearGradient>
                </defs>
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}
    </div>
  )
}
