import { useState, useEffect } from 'react'
import { fetchDashboard, fetchFundHistory } from '../api/axios'
import MetricCard from '../components/MetricCard'
import FundCard from '../components/FundCard'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'

const COLORS = ['#818cf8', '#34d399', '#f59e0b', '#f87171', '#22d3ee']

export default function Dashboard() {
  const [data, setData] = useState(null)
  const [chartData, setChartData] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const load = async () => {
      try {
        const res = await fetchDashboard()
        setData(res.data)
        const histPromises = res.data.funds.map(f => fetchFundHistory(f.fund_name))
        const hists = await Promise.all(histPromises)
        const merged = {}
        hists.forEach((h, i) => {
          h.data.dates.forEach((d, j) => {
            if (!merged[d]) merged[d] = { date: d }
            merged[d][h.data.fund_name] = h.data.prices[j]
          })
        })
        setChartData(Object.values(merged).sort((a, b) => a.date.localeCompare(b.date)))
      } catch (e) { console.error(e) }
      setLoading(false)
    }
    load()
  }, [])

  if (loading) return (
    <div className="flex items-center justify-center h-96">
      <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-400"></div>
    </div>
  )

  if (!data) return <p className="text-red-400">Failed to load dashboard data. Make sure the backend is running.</p>

  const avgCAGR = data.funds.reduce((s, f) => s + f.cagr, 0) / data.funds.length
  const avgVol = data.funds.reduce((s, f) => s + f.volatility, 0) / data.funds.length
  const avgSharpe = data.funds.reduce((s, f) => s + f.sharpe_ratio, 0) / data.funds.length
  const bestFund = [...data.funds].sort((a, b) => b.sharpe_ratio - a.sharpe_ratio)[0]

  return (
    <div className="space-y-6 animate-[fadeIn_0.5s_ease-out]">
      <div>
        <h1 className="text-3xl font-bold text-white">Dashboard</h1>
        <p className="text-slate-400 mt-1">Overview of all mutual fund performance metrics</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard label="Total Funds" value={data.total_funds} icon="📊" color="indigo" />
        <MetricCard label="Avg CAGR" value={`${(avgCAGR * 100).toFixed(2)}%`} icon="📈" color="green" subtitle="Compound Annual Growth" />
        <MetricCard label="Avg Volatility" value={`${(avgVol * 100).toFixed(2)}%`} icon="⚡" color="amber" subtitle="Annualized" />
        <MetricCard label="Best Risk-Adj" value={bestFund?.fund_name} icon="🏆" color="purple" subtitle={`Sharpe: ${avgSharpe.toFixed(2)}`} />
      </div>

      <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
        <h2 className="text-lg font-semibold text-white mb-4">Performance Comparison</h2>
        <ResponsiveContainer width="100%" height={350}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="date" stroke="#94a3b8" tick={{ fontSize: 11 }} tickFormatter={d => d.slice(0, 7)} />
            <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} />
            <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: 8 }} labelStyle={{ color: '#e2e8f0' }} />
            {data.funds.map((f, i) => (
              <Line key={f.fund_name} type="monotone" dataKey={f.fund_name} stroke={COLORS[i]} strokeWidth={2} dot={false} />
            ))}
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div>
        <h2 className="text-lg font-semibold text-white mb-4">Fund Overview</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {data.funds.map(f => <FundCard key={f.fund_name} fund={f} />)}
        </div>
      </div>
    </div>
  )
}
