import { useState, useEffect } from 'react'
import { useSearchParams } from 'react-router-dom'
import { fetchRecommendations } from '../api/axios'
import FundCard from '../components/FundCard'
import RiskMeter from '../components/RiskMeter'

export default function Recommendations() {
  const [searchParams] = useSearchParams()
  const [profile, setProfile] = useState(searchParams.get('profile') || 'Moderate')
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)

  const load = async (p) => {
    setLoading(true)
    try {
      const res = await fetchRecommendations(p)
      setData(res.data)
    } catch (e) { console.error(e) }
    setLoading(false)
  }

  useEffect(() => { load(profile) }, [profile])

  const profileColors = { Conservative: 'border-emerald-500 text-emerald-400', Moderate: 'border-amber-500 text-amber-400', Aggressive: 'border-red-500 text-red-400' }

  return (
    <div className="space-y-6 animate-[fadeIn_0.5s_ease-out]">
      <div>
        <h1 className="text-3xl font-bold text-white">Smart Recommendations</h1>
        <p className="text-slate-400 mt-1">Fund recommendations based on your risk profile</p>
      </div>

      <div className="flex gap-3">
        {['Conservative', 'Moderate', 'Aggressive'].map(p => (
          <button key={p} onClick={() => setProfile(p)}
            className={`px-5 py-2.5 rounded-lg font-semibold border transition-all ${profile === p
              ? profileColors[p] + ' bg-opacity-20 bg-slate-700'
              : 'border-slate-600 text-slate-400 hover:border-slate-500'
            }`}>
            {p}
          </button>
        ))}
      </div>

      {loading && (
        <div className="flex items-center justify-center h-48">
          <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-400"></div>
        </div>
      )}

      {data && !loading && (
        <div className="space-y-6">
          <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-6">
            <div className="flex items-center gap-6 flex-wrap">
              <div className="flex-1">
                <h2 className="text-xl font-bold text-white mb-2">Profile: {data.risk_profile}</h2>
                <p className="text-slate-400 leading-relaxed">{data.explanation}</p>
              </div>
              <RiskMeter level={data.risk_profile === 'Conservative' ? 'low' : data.risk_profile === 'Aggressive' ? 'high' : 'moderate'} />
            </div>
          </div>

          <h2 className="text-lg font-semibold text-white">Recommended Funds ({data.recommended_funds.length})</h2>
          {data.recommended_funds.length === 0 ? (
            <p className="text-slate-400">No funds match this risk profile currently.</p>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {data.recommended_funds.map(f => <FundCard key={f.fund_name} fund={f} />)}
            </div>
          )}
        </div>
      )}
    </div>
  )
}
