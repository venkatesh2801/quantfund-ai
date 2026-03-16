import { useState } from 'react'
import { submitQuestionnaire } from '../api/axios'
import { useNavigate } from 'react-router-dom'

const QUESTIONS = [
  { key: 'name', label: 'Your Name', type: 'text', placeholder: 'Enter your full name' },
  { key: 'email', label: 'Email (optional)', type: 'text', placeholder: 'your@email.com' },
  {
    key: 'age_group', label: 'Age Group', type: 'select',
    options: [
      { value: '18-25', label: '18 – 25 years' },
      { value: '26-35', label: '26 – 35 years' },
      { value: '36-50', label: '36 – 50 years' },
      { value: '50+', label: '50+ years' },
    ],
  },
  {
    key: 'investment_horizon', label: 'Investment Horizon', type: 'select',
    options: [
      { value: 'short', label: 'Short term (< 2 years)' },
      { value: 'medium', label: 'Medium term (2 – 5 years)' },
      { value: 'long', label: 'Long term (5+ years)' },
    ],
  },
  {
    key: 'risk_tolerance', label: 'Risk Tolerance', type: 'select',
    options: [
      { value: 'low', label: 'Low – I prefer safety over returns' },
      { value: 'medium', label: 'Medium – Balanced approach' },
      { value: 'high', label: 'High – I can handle significant volatility' },
    ],
  },
  {
    key: 'investment_goal', label: 'Investment Goal', type: 'select',
    options: [
      { value: 'savings', label: 'Emergency Savings' },
      { value: 'education', label: 'Education Fund' },
      { value: 'retirement', label: 'Retirement Planning' },
      { value: 'wealth', label: 'Wealth Building' },
    ],
  },
]

export default function Questionnaire() {
  const navigate = useNavigate()
  const [step, setStep] = useState(0)
  const [form, setForm] = useState({ name: '', email: '', age_group: '18-25', investment_horizon: 'medium', risk_tolerance: 'medium', investment_goal: 'wealth' })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const set = (k, v) => setForm(p => ({ ...p, [k]: v }))
  const q = QUESTIONS[step]
  const progress = ((step + 1) / QUESTIONS.length) * 100

  const submit = async () => {
    setLoading(true)
    try {
      const res = await submitQuestionnaire(form)
      setResult(res.data)
    } catch (e) { console.error(e) }
    setLoading(false)
  }

  const profileColors = { Conservative: 'text-emerald-400', Moderate: 'text-amber-400', Aggressive: 'text-red-400' }

  if (result) {
    return (
      <div className="max-w-2xl mx-auto space-y-6 animate-[fadeIn_0.5s_ease-out]">
        <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-8 text-center">
          <div className="text-5xl mb-4">🎯</div>
          <h2 className="text-2xl font-bold text-white mb-2">Your Risk Profile</h2>
          <p className={`text-4xl font-bold mt-4 ${profileColors[result.risk_profile] || 'text-white'}`}>
            {result.risk_profile}
          </p>
          <p className="text-slate-400 mt-4 leading-relaxed">{result.description}</p>
          <button onClick={() => navigate(`/recommendations?profile=${result.risk_profile}`)}
            className="mt-6 bg-indigo-500 hover:bg-indigo-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors">
            View Recommendations →
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6 animate-[fadeIn_0.5s_ease-out]">
      <div>
        <h1 className="text-3xl font-bold text-white">Risk Profile Questionnaire</h1>
        <p className="text-slate-400 mt-1">Answer a few questions to get personalized fund recommendations</p>
      </div>

      <div className="w-full bg-slate-700 rounded-full h-2">
        <div className="bg-indigo-500 h-2 rounded-full transition-all duration-500" style={{ width: `${progress}%` }} />
      </div>
      <p className="text-xs text-slate-400">Step {step + 1} of {QUESTIONS.length}</p>

      <div className="bg-[#1e293b] border border-slate-700 rounded-xl p-8">
        <label className="block text-lg font-semibold text-white mb-4">{q.label}</label>
        {q.type === 'text' ? (
          <input type="text" value={form[q.key]} onChange={e => set(q.key, e.target.value)} placeholder={q.placeholder}
            className="w-full bg-[#0f172a] border border-slate-600 rounded-lg px-4 py-3 text-white focus:border-indigo-500 focus:outline-none" />
        ) : (
          <div className="space-y-3">
            {q.options.map(o => (
              <label key={o.value}
                className={`flex items-center gap-3 p-4 rounded-lg border cursor-pointer transition-all ${form[q.key] === o.value
                    ? 'border-indigo-500 bg-indigo-500/10'
                    : 'border-slate-600 hover:border-slate-500'
                  }`}>
                <input type="radio" name={q.key} value={o.value} checked={form[q.key] === o.value}
                  onChange={e => set(q.key, e.target.value)} className="accent-indigo-500" />
                <span className="text-white">{o.label}</span>
              </label>
            ))}
          </div>
        )}

        <div className="flex justify-between mt-8">
          <button onClick={() => setStep(s => s - 1)} disabled={step === 0}
            className="px-6 py-2.5 rounded-lg text-slate-400 hover:text-white transition-colors disabled:opacity-30">
            ← Back
          </button>
          {step < QUESTIONS.length - 1 ? (
            <button onClick={() => setStep(s => s + 1)}
              className="bg-indigo-500 hover:bg-indigo-600 text-white px-6 py-2.5 rounded-lg font-semibold transition-colors">
              Next →
            </button>
          ) : (
            <button onClick={submit} disabled={loading || !form.name}
              className="bg-emerald-500 hover:bg-emerald-600 text-white px-6 py-2.5 rounded-lg font-semibold transition-colors disabled:opacity-50">
              {loading ? 'Submitting...' : 'Get My Profile'}
            </button>
          )}
        </div>
      </div>
    </div>
  )
}
